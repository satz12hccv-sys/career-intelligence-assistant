
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class MatchingService {

  private baseUrl = 'http://localhost:8000/api';

  constructor(private http: HttpClient) {}

  // Get all uploaded resumes
  getResumes(): Observable<any> {
    return this.http.get<any>(
      `${this.baseUrl}/resumes/list/`
    );
  }

  // Get all uploaded job descriptions
  getJobDescriptions(): Observable<any> {
    return this.http.get<any>(
      `${this.baseUrl}/jobs/list/`
    );
  }

  // Analyze resume against selected job description
  analyzeMatch(
    resumeId: number,
    jobDescriptionId: number
  ): Observable<any> {

    const payload = {
      resume_id: resumeId,
      job_description_id: jobDescriptionId
    };

    return this.http.post<any>(
      `${this.baseUrl}/resumes/job-match/`,
      payload
    );
  }
}
