import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Job } from './job.model';

@Injectable({ providedIn: 'root' })
export class JobService {
  private readonly apiUrl = 'http://localhost:8000/api/jobs/';

  constructor(private http: HttpClient) {}

  getJobDescriptions() {
  return this.http.get<any[]>(
    'http://localhost:8000/api/jobs/list/'
  );
}

  getJobs(location = ''): Observable<Job[]> {
    let params = new HttpParams();

    if (location.trim()) {
      params = params.set('location', location.trim());
    }

    return this.http.get<Job[]>(this.apiUrl, { params });
  }
}
