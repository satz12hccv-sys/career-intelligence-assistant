
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { MatchingService } from '../services/matching.service';

interface Resume {
  id: number;
  file: string;
  uploaded_at?: string;
}

interface JobDescription {
  id: number;
  title: string;
  company_name: string;
  uploaded_at?: string;
}

@Component({
  selector: 'app-matching',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './matching.html',
  styleUrls: ['./matching.scss']
})
export class MatchingComponent implements OnInit {

  resumes: Resume[] = [];
  jobDescriptions: JobDescription[] = [];

  resumeId: number | null = null;
  jobDescriptionId: number | null = null;

  matchResult: any = null;

  loading = false;
  loadingData = false;
  errorMessage = '';

  constructor(
    private matchingService: MatchingService
  ) {}

  ngOnInit(): void {
    this.loadDropdownData();
  }

  // Load resumes and job descriptions
  loadDropdownData(): void {

    this.loadingData = true;
    this.errorMessage = '';

    // Load resumes
    this.matchingService.getResumes().subscribe({
      next: (response: any) => {

        console.log('Resume API response:', response);

        this.resumes = Array.isArray(response)
          ? response
          : response?.results ?? [];

        console.log('Loaded resumes:', this.resumes);

        this.loadingData = false;
      },
      error: (error) => {
        console.error('Resume loading failed:', error);
        this.errorMessage = 'Unable to load resumes.';
        this.loadingData = false;
      }
    });

    // Load job descriptions
    this.matchingService.getJobDescriptions().subscribe({
      next: (response: any) => {

        console.log('Job Description API response:', response);

        this.jobDescriptions = Array.isArray(response)
          ? response
          : response?.results ?? [];

        console.log('Loaded job descriptions:', this.jobDescriptions);
      },
      error: (error) => {
        console.error('JD loading failed:', error);
        this.errorMessage = 'Unable to load job descriptions.';
      }
    });
  }

  // Display a friendly resume filename
  getResumeName(file: string): string {
    return file?.split('/').pop() || 'Uploaded Resume';
  }

  // Analyze selected resume and JD
  analyzeMatch(): void {

    if (!this.resumeId || !this.jobDescriptionId) {
      this.errorMessage =
        'Please select both a resume and a job description.';
      return;
    }

    this.loading = true;
    this.errorMessage = '';
    this.matchResult = null;

    this.matchingService.analyzeMatch(
      this.resumeId,
      this.jobDescriptionId
    ).subscribe({

      next: (response) => {
        this.matchResult = response;
        this.loading = false;
        console.log('Matching result:', response);
      },

      error: (error) => {
        this.errorMessage =
          error.error?.error || 'Resume matching failed.';

        this.loading = false;
        console.error('Matching error:', error);
      }
    });
  }

  get matchScore(): number {
    return Number(this.matchResult?.match_percentage || 0);
  }

  getScoreClass(): string {
    if (this.matchScore >= 75) return 'high';
    if (this.matchScore >= 50) return 'medium';
    return 'low';
  }
}
