function Dashboard() {

  const token = localStorage.getItem("token")

  return (
    <div>

      <h1>Dashboard</h1>

      {
        token
          ? <p>User Logged In</p>
          : <p>Please Login First</p>
      }

    </div>
  )
}

export default Dashboard