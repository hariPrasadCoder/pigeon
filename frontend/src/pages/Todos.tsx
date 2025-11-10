import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card"
import { Button } from "../components/ui/button"

export default function Todos() {
  return (
    <div className="flex-1 p-6">
      <div className="max-w-4xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-2xl font-bold">My Todos</h1>
          <Button>Add Todo</Button>
        </div>
        <div className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle className="text-base">No todos yet</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-gray-500">
                Create a todo or ask Pigeon AI to create one for you
              </p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  )
}
