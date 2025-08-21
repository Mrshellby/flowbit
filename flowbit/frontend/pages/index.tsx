import Link from 'next/link'
export default function Home(){
  return (<main style={{padding:24}}>
    <h1>Flowbit</h1>
    <p>AI-powered inspections for Solar, Wind & T&D.</p>
    <Link href="/dashboard">Go to Dashboard →</Link>
  </main>)
}
