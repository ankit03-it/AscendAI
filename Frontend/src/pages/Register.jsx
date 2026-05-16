import { useState } from "react"
import axios from "axios"

function Register() {

  const [name, setName] = useState("")
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [targetCompany, setTargetCompany] = useState("")

  const handleRegister = async (e) => {

    e.preventDefault()

    try {

      const response = await axios.post(
        "http://127.0.0.1:5000/register",
        {
          name,
          email,
          password,
          target_company: targetCompany
        }
      )

      console.log(response.data)

      alert("Registration Successful")

    } catch (error) {

      console.log(error)

      alert("Registration Failed")

    }
  }

  return (
    <div>

      <h1>Register</h1>

      <form onSubmit={handleRegister}>

        <input
          type="text"
          placeholder="Enter Name"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />

        <br /><br />

        <input
          type="email"
          placeholder="Enter Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        <br /><br />

        <input
          type="password"
          placeholder="Enter Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <br /><br />

        <input
          type="text"
          placeholder="Target Company"
          value={targetCompany}
          onChange={(e) => setTargetCompany(e.target.value)}
        />

        <br /><br />

        <button type="submit">
          Register
        </button>

      </form>

    </div>
  )
}

export default Register