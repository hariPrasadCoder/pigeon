import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card"
import { Button } from "../components/ui/button"

export default function Calendar() {
  return (
    <div className="flex-1 p-6">
      <div className="max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-2xl font-bold">Calendar</h1>
          <Button>Add Event</Button>
        </div>
        <Card>
          <CardHeader>
            <CardTitle>No events scheduled</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-gray-500">
              Create an event or ask Pigeon AI to schedule a meeting
            </p>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}
