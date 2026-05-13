import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { PdfViewerModule } from 'ng2-pdf-viewer';

import { FormOCRComponent } from './form-ocr.component';
import { FormOCRHeaderComponent } from './form-ocr-header.component';
import { FormOCRUploadComponent } from './form-ocr-upload.component';
import { FormOCREditComponent } from './form-ocr-edit.component';
import { FormOCRToolbarComponent } from './form-ocr-toolbar.component';
import { FormOCRPdfViewerComponent } from './form-ocr-pdf-viewer.component';
import { FormOCRFieldBoxesComponent } from './form-ocr-field-boxes.component';
import { FormOCRFieldListComponent } from './form-ocr-field-list.component';
import { FormOCRInspectorComponent } from './form-ocr-inspector.component';

import { FormOCRStateService } from './form-ocr.state.service';
import { FormOCRThemeService } from './form-ocr.theme.service';

@NgModule({
  declarations: [
    FormOCRComponent,
    FormOCRHeaderComponent,
    FormOCRUploadComponent,
    FormOCREditComponent,
    FormOCRToolbarComponent,
    FormOCRPdfViewerComponent,
    FormOCRFieldBoxesComponent,
    FormOCRFieldListComponent,
    FormOCRInspectorComponent,
  ],
  imports: [CommonModule, FormsModule, PdfViewerModule],
  providers: [FormOCRStateService, FormOCRThemeService],
  exports: [FormOCRComponent],
})
export class FormOCRModule {}
