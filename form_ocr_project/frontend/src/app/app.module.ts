import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { HttpClientModule } from '@angular/common/http';

import { AppComponent } from './app.component';
import { FormOCRModule } from './form-ocr/form-ocr.module';

@NgModule({
  declarations: [AppComponent],
  imports: [BrowserModule, HttpClientModule, FormOCRModule],
  providers: [],
  bootstrap: [AppComponent],
})
export class AppModule {}
