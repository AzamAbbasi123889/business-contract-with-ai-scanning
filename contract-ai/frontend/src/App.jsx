import { useState } from "react"
import Upload from "./components/Upload"
import Chat from "./components/Chat"
import "./index.css"
import "./App.css"

function App() {
  const [contractId, setContractId] = useState(null)
  const [contractName, setContractName] = useState("")

  const handleReset = () => {
    setContractId(null)
    setContractName("")
  }

  return (
    <div className="app">
      {contractId && (
        <button className="back-btn" onClick={handleReset}>
          ← Upload New Contract
        </button>
      )}
      <main className="main">
        {!contractId ? (
          <Upload onUpload={(id, name) => {
            setContractId(id)
            setContractName(name)
          }} />
        ) : (
          <Chat contractId={contractId} contractName={contractName} />
        )}
      </main>
    </div>
  )
}

export default App