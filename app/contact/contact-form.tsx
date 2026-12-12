"use client";

import { useActionState } from "react";
import { sendMessage, type ContactState } from "./actions";

const initial: ContactState = { status: "idle", message: "" };

export function ContactForm() {
  const [state, action, pending] = useActionState(sendMessage, initial);
  const { values } = state;

  return (
    <form action={action} className="contact-form">
      <label>
        নাম
        <input name="name" autoComplete="name" required maxLength={100} defaultValue={values?.name} />
      </label>
      <label>
        ইমেইল
        <input name="email" type="email" autoComplete="email" required maxLength={200} defaultValue={values?.email} />
      </label>
      <label>
        বার্তা
        <textarea name="message" required maxLength={5000} defaultValue={values?.message} />
      </label>
      <label className="trap" aria-hidden="true">
        Website
        <input name="website" tabIndex={-1} autoComplete="off" />
      </label>
      <button disabled={pending}>{pending ? "পাঠানো হচ্ছে…" : "পাঠান"}</button>
      <div role="status">
        {state.message && !pending && (
          <p className={state.status === "sent" ? "form-message ok" : "form-message"}>{state.message}</p>
        )}
      </div>
    </form>
  );
}
