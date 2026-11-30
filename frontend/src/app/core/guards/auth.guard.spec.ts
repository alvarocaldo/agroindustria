import { TestBed } from '@angular/core/testing';
import { Router, provideRouter } from '@angular/router';
import { describe, it, expect, vi } from 'vitest';
import { authGuard } from './auth.guard';
import { AuthService } from '../auth/auth.service';

describe('authGuard', () => {
  function setup(isAuthenticated: boolean) {
    const authMock = { isAuthenticated: vi.fn().mockReturnValue(isAuthenticated) };
    TestBed.configureTestingModule({
      providers: [
        provideRouter([]),
        { provide: AuthService, useValue: authMock },
      ],
    });
    return { authMock, router: TestBed.inject(Router) };
  }

  it('permite acceso cuando está autenticado', () => {
    setup(true);
    const result = TestBed.runInInjectionContext(() => authGuard({} as any, { url: '/inicio' } as any));
    expect(result).toBe(true);
  });

  it('redirige a login con returnUrl cuando no está autenticado', () => {
    const { router } = setup(false);
    const result = TestBed.runInInjectionContext(() => authGuard({} as any, { url: '/produccion/siembras/nueva' } as any));
    const tree = router.createUrlTree(['/login'], { queryParams: { returnUrl: '/produccion/siembras/nueva' } });
    expect(result.toString()).toBe(tree.toString());
  });
});
