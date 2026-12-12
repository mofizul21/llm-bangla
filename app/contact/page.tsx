import Link from "next/link";
import { InfoPage } from "@/components/info-page";
import { pageMetadata } from "@/components/site";
import { ContactForm } from "./contact-form";

const title = "যোগাযোগ";
const lead = "লেসনে ভুল পেয়েছেন, কিছু বুঝতে অসুবিধা হচ্ছে, কিংবা কোনো পরামর্শ আছে? এখানে লিখুন।";
export const metadata = pageMetadata({ href: "/contact", title, description: `বাংলায় LLM শিখি সাইটে যোগাযোগ। ${lead}` });

export default function Page() {
  return (
    <InfoPage href="/contact" title={title} lead={lead}>
      <p>
        কোনো লেসন নিয়ে লিখলে লেসনের নামটি উল্লেখ করুন, তাতে খুঁজে পাওয়া সহজ হয়। উত্তর দেওয়ার জন্যই ইমেইল ঠিকানা চাওয়া হয়। বিস্তারিত আছে{" "}
        <Link href="/privacy">গোপনীয়তা নীতিতে</Link>।
      </p>
      <ContactForm />
    </InfoPage>
  );
}
