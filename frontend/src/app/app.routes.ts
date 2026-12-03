import { Routes } from '@angular/router';
import { DashboardComponent } from './dashboard/dashboard';
import { JobsComponent } from './jobs/jobs';

export const routes: Routes = [
  { path: 'dashboard', component: DashboardComponent },
   { path: 'jobs', component: JobsComponent },

  { path: '', redirectTo: 'dashboard', pathMatch: 'full' }
];
