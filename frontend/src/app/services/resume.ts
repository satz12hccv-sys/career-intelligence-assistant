import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface ResumeUploadResponse {
  id: number;
  file: string;
  uploaded_at: string;
}
export interface MatchResult {
  resume_id: number;
  match_percentage: number;
  matched_skills: string[];
  missing_skills: string[];
}

@Injectable({ providedIn: 'root' })
export class ResumeService {
  private http = inject(HttpClient);
  private readonly uploadUrl = 'http://localhost:8000/api/resumes/upload/';

  upload(file: File): Observable<ResumeUploadResponse> {
    const formData = new FormData();
    formData.append('file', file);

    // Do not manually set Content-Type; the browser adds the multipart boundary.
    return this.http.post<ResumeUploadResponse>(this.uploadUrl, formData);
  }
  matchResume(
    resumeId: number,
    requiredSkills: string[]
  ): Observable<MatchResult> {
    return this.http.post<MatchResult>(`${this.uploadUrl}/match/`, {
      resume_id: resumeId,
      required_skills: requiredSkills
    });
  }
}
