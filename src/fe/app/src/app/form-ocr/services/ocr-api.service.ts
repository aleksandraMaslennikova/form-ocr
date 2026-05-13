import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

const BASE = '';

export interface GetFieldResponse {
  name: string;
  coordinates: number[];
}

export interface GetPageResponse {
  page_number: number;
  fields: GetFieldResponse[];
}

export interface GetFormResponse {
  form_uuid: string;
  pages: GetPageResponse[];
}

export interface ExtractResponse {
  form_uuid: string;
}

@Injectable({ providedIn: 'root' })
export class OcrApiService {
  constructor(private http: HttpClient) {}

  extractFieldCoordinates(file: File): Observable<ExtractResponse> {
    const fd = new FormData();
    fd.append('file', file, file.name);
    return this.http.post<ExtractResponse>(`${BASE}/unfilled-form/extract-field-coordinates`, fd);
  }

  getForm(formUuid: string): Observable<GetFormResponse> {
    return this.http.get<GetFormResponse>(`${BASE}/unfilled-form/${formUuid}`);
  }

  getPdf(formUuid: string): Observable<Blob> {
    return this.http.get(`${BASE}/unfilled-form/${formUuid}/pdf`, { responseType: 'blob' });
  }

  addField(formUuid: string, pageNumber: number, fieldName: string, coordinates: number[]): Observable<GetFieldResponse> {
    return this.http.post<GetFieldResponse>(
      `${BASE}/unfilled-form/${formUuid}/pages/${pageNumber}/fields`,
      { field_name: fieldName, coordinates }
    );
  }

  updateField(formUuid: string, pageNumber: number, oldName: string, newName: string, coordinates: number[]): Observable<GetFieldResponse> {
    return this.http.put<GetFieldResponse>(
      `${BASE}/unfilled-form/${formUuid}/pages/${pageNumber}/fields/${encodeURIComponent(oldName)}`,
      { field_name: newName, coordinates }
    );
  }

  deleteField(formUuid: string, pageNumber: number, fieldName: string): Observable<void> {
    return this.http.delete<void>(
      `${BASE}/unfilled-form/${formUuid}/pages/${pageNumber}/fields/${encodeURIComponent(fieldName)}`
    );
  }
}
