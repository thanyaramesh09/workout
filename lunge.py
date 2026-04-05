import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function Lunge() {
  return (
    <WorkoutDetector
      exerciseName="Lunge"
      downThreshold={100}
      upThreshold={160}
      feedbackMessages={{
        start: "Let’s do lunges! Step forward and bend your knee!",
        down: "Lower down — keep your balance!",
        up: "Push back to standing! Nice one!",
      }}
    />
  );
}
