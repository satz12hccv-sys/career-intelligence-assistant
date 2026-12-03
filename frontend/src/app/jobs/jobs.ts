import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Job } from './job.model';
import { JobService } from './job.service';
import { ResumeService, MatchResult } from './../services/resume';

@Component({
  selector: 'app-jobs',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './jobs.html',
  styleUrl: './jobs.scss'
})
export class JobsComponent implements OnInit {
  jobs: Job[] = [];
  location = '';
  loading = false;
  errorMessage = '';

  // Set this to the ID returned when a resume is uploaded.
  selectedResumeId: number | null = null;

  matchResults: Record<number, MatchResult> = {};
  matchingJobId: number | null = null;

  constructor(
    private jobService: JobService,
    private resumeService: ResumeService
  ) {}

  
  ngOnInit(): void {
  const savedResumeId = localStorage.getItem('selectedResumeId');
  this.selectedResumeId = savedResumeId ? Number(savedResumeId) : null;

  this.loadJobs();
}


  loadJobs(): void {
    this.loading = true;
    this.errorMessage = '';

    this.jobService.getJobs(this.location).subscribe({
      next: (response) => {
        this.jobs = response;

        this.loading = false;
      },
      error: (error) => {
        console.error('Jobs request failed:', error);
        this.errorMessage =
          'Could not load jobs. Check the Django server and API response.';
        this.loading = false;
      }
    });
  }

  matchJob(job: Job): void {
    if (this.selectedResumeId === null) {
      this.errorMessage = 'Upload a resume before matching it to a job.';
      return;
    }

    this.matchingJobId = job.id;
    this.errorMessage = '';

    this.resumeService
      .matchResume(this.selectedResumeId, job.required_skills)
      .subscribe({
        next: (result:any) => {
          this.matchResults[job.id] = result;
          this.matchingJobId = null;
        },
        error: (error:any) => {
          console.error('Resume matching failed:', error);
          this.errorMessage = 'Could not match the resume to this job.';
          this.matchingJobId = null;
        }
      });
  }
}
