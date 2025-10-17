'use client';

import { useState, useEffect } from 'react';
import Layout from '@/components/Layout';
import api from '@/lib/api';

interface Incident {
  id: number;
  title: string;
  status: string;
  current_step: string;
  assignee: { username: string } | null;
  created_at: string;
}

export default function IncidentsPage() {
  const [incidents, setIncidents] = useState<Incident[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchIncidents = async () => {
      try {
        const response = await api.get('/incidents/');
        setIncidents(response.data);
      } catch (err) {
        setError('Failed to fetch incidents.');
      } finally {
        setLoading(false);
      }
    };
    fetchIncidents();
  }, []);

  if (loading) return <Layout><p>Loading...</p></Layout>;
  if (error) return <Layout><p className="text-red-500">{error}</p></Layout>;

  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-4">Incidents</h1>
      <div className="bg-white shadow-md rounded-lg p-4">
        <table className="min-w-full">
          <thead>
            <tr>
              <th className="text-left py-2">Title</th>
              <th className="text-left py-2">Status</th>
              <th className="text-left py-2">Step</th>
              <th className="text-left py-2">Assignee</th>
              <th className="text-left py-2">Created At</th>
            </tr>
          </thead>
          <tbody>
            {incidents.map(incident => (
              <tr key={incident.id} className="border-t">
                <td className="py-2">{incident.title}</td>
                <td className="py-2">{incident.status}</td>
                <td className="py-2">{incident.current_step}</td>
                <td className="py-2">{incident.assignee?.username || 'Unassigned'}</td>
                <td className="py-2">{new Date(incident.created_at).toLocaleDateString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </Layout>
  );
}