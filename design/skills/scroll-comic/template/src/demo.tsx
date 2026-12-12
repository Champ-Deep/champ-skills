import { InkwellScrollComic } from "@/components/ui/inkwell-scroll-comic"
// Six images and seven sound files go in src/assets before you build. See SKILL.md, steps 2 and 4.
import walk from "@/assets/comic/panel-walk.webp"
import face from "@/assets/comic/panel-face.webp"
import steps from "@/assets/comic/panel-steps.webp"
import moon from "@/assets/comic/moon.webp"
import hand from "@/assets/comic/inset-hand.webp"
import boot from "@/assets/comic/inset-boot.webp"
import l0 from "@/assets/audio/line-0.mp3"
import l1 from "@/assets/audio/line-1.mp3"
import l2 from "@/assets/audio/line-2.mp3"
import l3 from "@/assets/audio/line-3.mp3"
import l4 from "@/assets/audio/line-4.mp3"
import l5 from "@/assets/audio/line-5.mp3"
import ambient from "@/assets/audio/ambient.mp3"

// The LakeB2B "Holding Back" episode, Dec 2026. Swap every line for the new story.
const captions = [
  "Episode 01. Max Mailer has 800 million contacts. His plan is to email every one of them tonight.",
  "Lina runs data. She has heard this plan before.",
  "Max: \"Spam is a feeling. Feelings pass.\"",
  "Lina: \"Your domain's reputation doesn't. Gmail holds a grudge.\"",
  "So she finds the few hundred who are shopping right now, and checks that each email still works.",
  "Then one red dot, a buyer who is ready, is all you can see.",
]

export default function Demo() {
  return (
    <InkwellScrollComic
      height="100svh"
      name="Holding Back"
      captions={captions}
      outro="Find the few who are buying."
      tagline="Intent data from LakeB2B"
      cta={{ label: "Try LakeB2B", href: "https://www.lakeb2b.com" }}
      images={{ walk, face, steps, moon, hand, boot }}
      audio={{ voices: [l0, l1, l2, l3, l4, l5], music: ambient, musicVolume: 0.22 }}
      labels={{
        walk: "Panel one: Max Mailer and Lina at their desks in a pixel art office floating in space",
        face: "Panel two: Max Mailer, an envelope with a top hat and a red cape, grins and raises a finger",
        steps: "Panel three: Max and Lina on armchairs at sunset, a red dot glowing on Lina's laptop",
      }}
    />
  )
}
