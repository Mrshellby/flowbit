import dynamic from 'next/dynamic'
import { useEffect, useState } from 'react'
import axios from 'axios'
const Map = dynamic(() => import('../components/Map'), { ssr: false })
const API = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'
export default function Dashboard(){
  const [sites, setSites] = useState<any[]>([])
  const [anoms, setAnoms] = useState<any[]>([])
  useEffect(() => {
    axios.get(`${API}/sites`).then(r => setSites(r.data || []))
    axios.get(`${API}/anomalies`).then(r => setAnoms(r.data || []))
  }, [])
  return (<main style={{height:'100vh', display:'flex', flexDirection:'column'}}>
    <h2 style={{padding:12}}>Flowbit Dashboard</h2>
    <div style={{flex:1}}>
      <Map sites={sites} anomalies={anoms} />
    </div>
  </main>)
}
