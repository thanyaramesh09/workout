import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function Burpees() {
  return (
    <WorkoutDetector
      exerciseName="Burpees"
      feedbackMessages={{
        start: "Time for burpees! Go down, push up, jump!",
        mid: "Explode up!",
        end: "You crushed it!",
      }}
    />
  );
}
