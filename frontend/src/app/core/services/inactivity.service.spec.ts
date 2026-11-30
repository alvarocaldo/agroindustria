import { TestBed } from '@angular/core/testing';
import { signal } from '@angular/core';
import { describe, it, expect, beforeEach, afterEach, vi } from 'vitest';
import { InactivityService } from './inactivity.service';
import { AuthService } from '../auth/auth.service';
import { ToastService } from './toast.service';

describe('InactivityService (RNF-08)', () => {
  beforeEach(() => {
    vi.useFakeTimers();
  });

  afterEach(() => {
    vi.useRealTimers();
    vi.restoreAllMocks();
  });

  it('cierra sesión tras 10 minutos de inactividad y muestra toast', async () => {
    const isAuthenticated = signal(true);
    const authMock = {
      isAuthenticated,
      logout: vi.fn(() => isAuthenticated.set(false)),
    };
    const toastMock = { info: vi.fn() };

    TestBed.configureTestingModule({
      providers: [
        InactivityService,
        { provide: AuthService, useValue: authMock },
        { provide: ToastService, useValue: toastMock },
      ],
    });

    TestBed.inject(InactivityService);
    TestBed.flushEffects();
    await vi.advanceTimersByTimeAsync(0);

    await vi.advanceTimersByTimeAsync(10 * 60 * 1000 - 1);
    expect(authMock.logout).not.toHaveBeenCalled();

    await vi.advanceTimersByTimeAsync(1);
    expect(authMock.logout).toHaveBeenCalledTimes(1);
    expect(toastMock.info).toHaveBeenCalledWith('Sesión cerrada por inactividad (10 minutos)');
  });

  it('la actividad reinicia el temporizador', async () => {
    const isAuthenticated = signal(true);
    const authMock = {
      isAuthenticated,
      logout: vi.fn(() => isAuthenticated.set(false)),
    };
    const toastMock = { info: vi.fn() };

    TestBed.configureTestingModule({
      providers: [
        InactivityService,
        { provide: AuthService, useValue: authMock },
        { provide: ToastService, useValue: toastMock },
      ],
    });

    TestBed.inject(InactivityService);
    TestBed.flushEffects();
    await vi.advanceTimersByTimeAsync(0);

    await vi.advanceTimersByTimeAsync(9 * 60 * 1000);
    document.dispatchEvent(new Event('click'));

    await vi.advanceTimersByTimeAsync(2 * 60 * 1000);
    expect(authMock.logout).not.toHaveBeenCalled();

    await vi.advanceTimersByTimeAsync(8 * 60 * 1000);
    expect(authMock.logout).toHaveBeenCalledTimes(1);
  });
});
