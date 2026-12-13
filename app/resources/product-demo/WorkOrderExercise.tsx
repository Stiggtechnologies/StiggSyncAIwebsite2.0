"use client";

import { useRef, useState } from "react";
import { APP_PUBLIC_DEMO_URL } from "@/lib/site-links";

const question = "Which truck merits a front strut review? Count each completed corrective order once. Our fleet also calls a front strut a front suspension cylinder. Show the order IDs for each truck and the leading truck’s share. What evidence and whose approval would we still need before changing a component?";

export function WorkOrderExercise({ csv }: { csv: string }) {
  const [status, setStatus] = useState("");
  const field = useRef<HTMLTextAreaElement>(null);
  const prompt = question + "\n\n" + csv.trimEnd();

  async function copyExercise() {
    try {
      await navigator.clipboard.writeText(prompt);
      setStatus("Copied. Open the demo and paste the exercise into the question field.");
    } catch {
      field.current?.focus();
      field.current?.select();
      setStatus("The exercise is selected. Use your device’s Copy command, then paste it into the demo.");
    }
  }

  return (
    <section id="work-order-exercise" aria-labelledby="exercise-heading" className="mt-14 border-t border-bone/20 pt-10">
      <h2 id="exercise-heading" className="text-3xl font-semibold">Which truck needs a closer look?</h2>
      <label htmlFor="exercise-text" className="mt-4 block leading-7 text-bone/70">
        Copy the question and nine fictional work-order rows, then paste them into the public demo.
      </label>
      <textarea id="exercise-text" ref={field} readOnly value={prompt} rows={6}
        className="mt-4 w-full rounded-sm border border-bone/20 bg-ink p-4 text-bone" />
      <div className="mt-4 flex flex-wrap items-center gap-5">
        <button type="button" onClick={copyExercise} className="min-h-[44px] rounded-sm bg-cyan-300 px-4 font-semibold text-ink">
          Copy question and work orders
        </button>
        <a href={APP_PUBLIC_DEMO_URL} className="inline-flex min-h-[44px] items-center font-semibold text-cyan-300 underline">Open demo</a>
        <a href="/examples/fleet-work-orders.csv" download className="inline-flex min-h-[44px] items-center text-bone/75 underline">Download CSV</a>
      </div>
      <p role="status" className="mt-2 text-sm text-bone/70">{status}</p>
    </section>
  );
}
