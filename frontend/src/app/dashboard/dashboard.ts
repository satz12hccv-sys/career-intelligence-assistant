import { Component, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ResumeService, ResumeUploadResponse } from '../services/resume';
import { MatchingComponent } from '../matching/matching';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, MatchingComponent],
  templateUrl: './dashboard.html',
  styleUrl: './dashboard.scss'
})
export class DashboardComponent {
  private resumeService = inject(ResumeService);

  selectedFile: File | null = null;
  selectedResumeId: number | null = null;
  uploading = false;
  uploadMessage = '';
  uploadError = '';

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    this.selectedFile = input.files?.[0] ?? null;
    this.uploadMessage = '';
    this.uploadError = '';

    if (this.selectedFile) {
      const allowedTypes = [
        'application/pdf',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
      ];

      if (!allowedTypes.includes(this.selectedFile.type)) {
        this.uploadError = 'Choose a PDF or DOCX file.';
        this.selectedFile = null;
        input.value = '';
        return;
      }

      if (this.selectedFile.size > 10 * 1024 * 1024) {
        this.uploadError = 'File must be 10 MB or smaller.';
        this.selectedFile = null;
        input.value = '';
      }
    }
  }

  uploadResume(): void {
    if (!this.selectedFile || this.uploading) return;

    this.uploading = true;
    this.uploadError = '';
    this.uploadMessage = '';

    this.resumeService.upload(this.selectedFile).subscribe({
      next: (response: ResumeUploadResponse) => {
        this.uploading = false;
        this.selectedResumeId = response.id;
        localStorage.setItem('selectedResumeId', String(response.id));
        this.uploadMessage = 'Resume uploaded successfully.';
        console.log('Uploaded resume:', response);
      },
      error: (error: any) => {
        this.uploading = false;
        this.uploadError =
          error.status === 0
            ? 'Could not reach the server. Check that Django is running and CORS is configured.'
            : error.status === 401 || error.status === 403
              ? 'Please sign in before uploading.'
              : error.status === 400
                ? 'The file was rejected. Check its format and size.'
                : 'Upload failed. Please try again.';
        console.error('Resume upload failed:', error);
      }
    });
  }
}
