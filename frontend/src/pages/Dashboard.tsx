import {useState, useEffect} from 'react'
import {api} from '../lib/api'

export default function Dashboard() {
    const [status, setStatus] = useState<string>('Loading...')

    useEffect(() => {
        api.get('/health')
            .then(r => setStatus(r.data.status))
            .catch(() => setStatus('Offline'))
    }, [])

    return (
        <div className="p-6">
            <h1 className="text-2xl font-bold">Dashboard</h1>
            <p className="mt-2">Backend status: <span className='font-mono'>{status}</span></p>
        </div>
    )
}
