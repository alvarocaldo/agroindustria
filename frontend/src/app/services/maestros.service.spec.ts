import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { MaestrosService } from './maestros.service';
import { environment } from '../../environments/environment';

describe('MaestrosService', () => {
  let service: MaestrosService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({ providers: [provideHttpClient(), provideHttpClientTesting()] });
    service = TestBed.inject(MaestrosService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => httpMock.verify());

  it('listar hace GET por entidad', () => {
    service.listar('productos').subscribe((rows) => expect(rows.length).toBe(1));
    const req = httpMock.expectOne(`${environment.apiUrl}/maestros/productos`);
    expect(req.request.method).toBe('GET');
    req.flush([{ id_producto: 'P1', nombre_producto: 'Papa', id_categoria: 'C1', precio_unit: 1 }]);
  });

  it('crear hace POST por entidad', () => {
    const body = { nombre_categoria: 'Nueva' };
    service.crear('categorias', body).subscribe((res) => expect(res.id_categoria).toBe('CAT1'));
    const req = httpMock.expectOne(`${environment.apiUrl}/maestros/categorias`);
    expect(req.request.method).toBe('POST');
    expect(req.request.body).toEqual(body);
    req.flush({ id_categoria: 'CAT1', nombre_categoria: 'Nueva' });
  });
});
