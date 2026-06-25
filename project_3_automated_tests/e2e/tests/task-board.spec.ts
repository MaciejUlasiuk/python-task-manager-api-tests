import { test, expect } from "@playwright/test";

test("page renders heading", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Task Board Demo" })).toBeVisible();
});

test("user can add a todo task", async ({ page }) => {
  await page.goto("/");
  await page.getByPlaceholder("Task title").fill("Prepare report");
  await page.getByRole("button", { name: "Add task" }).click();

  await expect(page.locator(".task-card")).toContainText("Prepare report");
  await expect(page.locator(".task-card")).toContainText("todo");
});

test("validation appears for empty title", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("button", { name: "Add task" }).click();

  await expect(page.getByText("Title is required")).toBeVisible();
});

test("filter shows only done tasks", async ({ page }) => {
  await page.goto("/");
  await page.getByPlaceholder("Task title").fill("Todo item");
  await page.getByRole("button", { name: "Add task" }).click();
  await page.getByPlaceholder("Task title").fill("Done item");
  await page.locator("#task-status").selectOption("done");
  await page.getByRole("button", { name: "Add task" }).click();
  await page.getByRole("button", { name: "Done" }).click();

  await expect(page.locator(".task-card")).toHaveCount(1);
  await expect(page.locator(".task-card")).toContainText("Done item");
});

