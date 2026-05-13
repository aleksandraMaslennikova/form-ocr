export type FieldType = 'text' | 'email' | 'phone' | 'date' | 'number' | 'signature' | 'checkbox';

export interface FormField {
  id: string;      // equals the BE field name (path param for updates)
  page: number;
  name: string;    // current name (may differ from id during rename)
  type: FieldType;
  x: number;       // relative 0..1
  y: number;
  w: number;
  h: number;
}

export interface BoundingBox {
  x: number;
  y: number;
  w: number;
  h: number;
}

export interface RawBeField {
  page: number;
  name: string;
  coords: number[]; // [x0, y0, x1, y1] in PDF units
}

export interface FormOCRState {
  phase: 0 | 1;
  fileName: string;
  fileSize: number;
  uploading: boolean;
  uploadError: string;
  formUuid: string;
  totalPages: number;
  rawFields: RawBeField[];
  pageDimensions: Record<number, { w: number; h: number }>;
  renderedDimensions: Record<number, { w: number; h: number }>;
  fields: FormField[];
  selectedId: string | null;
  hoverId: string | null;
  mode: 'select' | 'draw';
  drawing: BoundingBox | null;
  page: number;
  history: FormField[][];
  submitted: boolean;
}

export const TYPE_LABEL: Record<FieldType, string> = {
  text: 'Aa',
  email: '@',
  phone: '☎',
  date: '▤',
  number: '#',
  signature: '✎',
  checkbox: '☐',
};
