import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import App from "./App";

describe("App", () => {
  it("renders the generation workspace and primary action", () => {
    render(<App />);

    expect(screen.getByRole("heading", { name: /content operations/i })).toBeInTheDocument();
    expect(screen.getByLabelText(/campaign topic/i)).toBeInTheDocument();
    expect(screen.getByRole("button", { name: /generate package/i })).toBeInTheDocument();
  });

  it("lets operators toggle content types", async () => {
    const user = userEvent.setup();
    render(<App />);

    const videoToggle = screen.getByRole("checkbox", { name: /video/i });
    await user.click(videoToggle);

    expect(videoToggle).toBeChecked();
  });
});
