import { Component } from '@angular/core';
import { JobService } from '../jobs/job.service';
import { CommonModule } from '@angular/common';
@Component({
  imports: [CommonModule],
  selector: 'app-job-list',
  standalone: true,
  styleUrl: './job-list.scss',
  templateUrl: './job-list.html',
})
export class JobList {

  jobDescriptions: any[] = [];

constructor(private jobService: JobService) {}

ngOnInit() {
  this.loadJobDescriptions();
}

loadJobDescriptions() {
  this.jobService.getJobDescriptions().subscribe({
    next: (response) => {
      this.jobDescriptions = response;
      console.log(this.jobDescriptions);
    },
    error: (error) => {
      console.error('Error loading jobs', error);
    }
  });
}
}

