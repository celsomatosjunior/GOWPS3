// SPDX-License-Identifier: GPL-2.0-only
/*
 * GOW3 Native: escolha do motor de desenho do RSX em tempo de execução (Windows).
 *
 * O main.cpp do modelo do ps3recomp liga só o backend D3D12. Ele grava os desenhos e só os executa
 * no flip, então não devolve um quadro à memória do PS3 no meio dele, e o God of War III precisa
 * disso: copia o buffer de tela para a memória principal com o NV3089, filtra-o com o MLAA nos SPUs
 * e o usa de volta como textura. RSX_LIVE_DRAW=1 troca pelo motor "live draw"
 * (libs/video/rsx_live_draw.c), que desenha na hora: a janela fica com o backend nulo e o live
 * draw apresenta nela, como faz o boot_main do ps3recomp. Sem a variável, nada muda.
 *
 * O gow3_build.py troca os três rsx_backend_* do main.cpp por gow3_rsx_init/present/pump.
 */
#ifdef _WIN32
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <windows.h>

extern "C" uint8_t* vm_base;

extern "C" int  rsx_d3d12_backend_init(uint32_t w, uint32_t h, const char* title);
extern "C" void rsx_d3d12_backend_present(void);
extern "C" int  rsx_d3d12_backend_pump_messages(void);
extern "C" int  rsx_live_draw_enabled(void);
extern "C" int  rsx_live_draw_init(void* hwnd, uint32_t w, uint32_t h,
                                   const uint8_t* (*guest_ptr)(void*, uint32_t, uint32_t, uint32_t),
                                   void* user);
extern "C" void rsx_live_draw_present(uint32_t buffer_id);
extern "C" int  rsx_null_backend_init(uint32_t w, uint32_t h, const char* title);
extern "C" int  rsx_null_backend_pump_messages(void);
extern "C" void* rsx_null_backend_get_hwnd(void);
extern "C" void rsx_null_backend_suppress_present(int on);
extern "C" uint32_t cellGcmResolveLocated(int local, uint32_t offset);
extern "C" uint32_t cellGcmResolveIO(uint32_t offset);
extern "C" unsigned cellGcmGetCurrentDisplayBufferId(void);

static int s_live = 0;   /* live draw escolhido E inicializado */

/* 1 quando o RSX do RPCS3 (gow3_rsx_rpcs3.cpp, PS3_RSX=rpcs3) assumiu: a janela fica com o backend nulo,
 * sem apresentar nada, e o Vulkan do RPCS3 apresenta nela. */
extern "C" { int g_gow3_rsx_external = 0; }

/* (location, offset) -> memória do host. location 0 é a memória local do RSX, 1 a principal (pela
 * tabela de IO). O intervalo inteiro precisa ser válido. Igual ao boot_main. */
static const uint8_t* live_guest_ptr(void*, uint32_t location, uint32_t offset, uint32_t min_bytes)
{
    if (!vm_base) return nullptr;
    uint32_t ea;
    if (location == 0) {
        ea = cellGcmResolveLocated(1, offset);
    } else {
        ea = cellGcmResolveIO(offset);
        if (!ea) ea = cellGcmResolveLocated(0, offset);
    }
    if (!ea || ea == 0xFFFFFFFFu || (uint64_t)ea + min_bytes > 0x100000000ull) return nullptr;
    return vm_base + ea;
}

/* Registra no log, uma vez, as variáveis de configuração definidas no processo (ambiente, rodar ou .env já lido),
 * para que cada teste prove com que chaves rodou. Só os prefixos de configuração do port. */
static void gow3_log_chaves(void)
{
    static const char* const pref[] = { "GOW3_", "SPU_", "SPURS_", "GCM_", "PS3_", "RSX_", "VDEC_", "BENCH_" };
    static const char* const fora[] = { "TOKEN", "SECRET", "SENHA", "PASS", "KEY" };   /* nunca no log */
    char* env = GetEnvironmentStringsA();
    if (!env) return;
    static char linha[16384];
    size_t n = (size_t)snprintf(linha, sizeof linha, "[chaves] ativas no início:");
    for (const char* v = env; *v && n < sizeof linha - 2; v += strlen(v) + 1) {
        bool ok = false;
        for (const char* p : pref) if (strncmp(v, p, strlen(p)) == 0) { ok = true; break; }
        if (!ok) continue;
        const char* eq = strchr(v, '=');
        const size_t nome = eq ? (size_t)(eq - v) : strlen(v);
        for (const char* f : fora)
            for (size_t k = 0; k + strlen(f) <= nome; k++)
                if (_strnicmp(v + k, f, strlen(f)) == 0) { ok = false; break; }
        if (!ok) continue;
        n += (size_t)snprintf(linha + n, sizeof linha - n, " %s", v);
    }
    if (n > sizeof linha - 2) n = sizeof linha - 2;
    linha[n] = 10; linha[n + 1] = 0;
    fflush(stdout);
    fputs(linha, stderr);   /* uma escrita só: não se mistura com a saída das outras threads */
    fflush(stderr);
    FreeEnvironmentStringsA(env);
}

extern "C" int gow3_rsx_init(uint32_t w, uint32_t h, const char* title)
{
    gow3_log_chaves();
    if (g_gow3_rsx_external) {
        if (rsx_null_backend_init(w, h, title) != 0) return -1;
        rsx_null_backend_suppress_present(1);
        /* PS3_JANELA_FUNDO abre a janela minimizada, e uma janela minimizada não tem área: a swapchain do
         * Vulkan não se monta. Aqui ela volta ao tamanho normal, sem foco e atrás das outras janelas. */
        if (getenv("PS3_JANELA_FUNDO")) {
            HWND hw = (HWND)rsx_null_backend_get_hwnd();
            ShowWindow(hw, SW_SHOWNOACTIVATE);
            SetWindowPos(hw, HWND_BOTTOM, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE);
            /* A swapchain e o RSX do RPCS3 podem trazer a janela para a frente depois daqui: durante a
             * inicialização (~30 s) ela volta para baixo de tempos em tempos, sem foco, para não atrapalhar
             * quem está digitando em outra janela. Depois disso fica onde o usuário a puser. */
            CreateThread(nullptr, 0, [](LPVOID p) -> DWORD {
                const HWND h = (HWND)p;
                for (int t = 0; t < 30; t++) {
                    Sleep(1000);
                    if (GetForegroundWindow() == h) {   /* tomou o foco sozinha: devolve à janela de baixo */
                        HWND prox = GetWindow(h, GW_HWNDNEXT);
                        while (prox && !IsWindowVisible(prox)) prox = GetWindow(prox, GW_HWNDNEXT);
                        if (prox) SetForegroundWindow(prox);
                    }
                    SetWindowPos(h, HWND_BOTTOM, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE);
                }
                return 0;
            }, hw, 0, nullptr);
        }
        s_live = 2;
        fprintf(stderr, "[gow3-rsx] janela do backend nulo para o RSX do RPCS3\n");
        return 0;
    }
    if (rsx_live_draw_enabled()) {
        if (rsx_null_backend_init(w, h, title) == 0 &&
            rsx_live_draw_init(rsx_null_backend_get_hwnd(), w, h, live_guest_ptr, nullptr) == 0) {
            s_live = 1;
            rsx_null_backend_suppress_present(1);
            fprintf(stderr, "[gow3-rsx] live draw ligado (D3D12)\n");
            return 0;
        }
        fprintf(stderr, "[gow3-rsx] live draw falhou; voltando ao backend D3D12\n");
    }
    return rsx_d3d12_backend_init(w, h, title);
}

/* Apresenta o buffer para o qual o jogo virou (o live draw procura a superfície registrada nele). */
extern "C" void gow3_rsx_present(void)
{
    if (s_live == 2) return;   /* o RSX do RPCS3 apresenta sozinho */
    if (s_live) rsx_live_draw_present(cellGcmGetCurrentDisplayBufferId());
    else        rsx_d3d12_backend_present();
}

extern "C" int gow3_rsx_pump(void)
{
    return s_live ? rsx_null_backend_pump_messages() : rsx_d3d12_backend_pump_messages();
}
#endif
