"""Smoke tests for the standalone v3.1.0 export. Run from the repository root."""

import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def check_controls(page, width, height):
    page.set_viewport_size({"width": width, "height": height})
    page.goto(Path("dist/index.html").resolve().as_uri()+'?lang=ru')
    expect(page.locator("h1")).to_contain_text("Больница призраков v3.1.0")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator("#sound").tap()
    expect(page.locator("#sound")).to_contain_text("🔇")
    page.locator("#start").tap()
    expect(page.locator("#shade")).to_be_hidden()
    expect(page.locator("#place")).to_contain_text("Этаж 1/5")
    page.get_by_role("button", name="Вперёд").tap()
    page.keyboard.press("ArrowUp")
    expect(page.locator("#status")).to_have_text("В безопасности")
    page.keyboard.press("Space")
    expect(page.locator("#action")).to_be_disabled()
    page.locator("#mapToggle").tap()
    expect(page.locator("#mapToggle")).to_have_text("Карта: выкл")
    page.locator("#reset").tap()
    expect(page.locator("#caught")).to_have_text("Пойман: 0")
    expect(page.locator("#status")).to_have_text("Найди выход")
    print("Controls passed", width, height)


def check_floors(page):
    # Take each shortest path synchronously so ghost movement cannot affect the
    # test. Exercise normal box exits, level transitions and the victory screen.
    page.evaluate("""() => {
        for (let level = 1; level <= 5; level++) {
            if (mode !== 'hospital' || floor !== level) throw Error('Wrong floor');
            for (let step = 0; step < W * H && mode === 'hospital'; step++) {
                if (hidden) action();
                const next = nextStep(player, exit);
                if (!next) throw Error('No exit on floor ' + level);
                move(next.x - player.x, next.y - player.y);
            }
            if (level < 5) {
                if (mode !== 'floor-intro') throw Error('No transition');
                document.querySelector('#start').click();
            }
        }
    }""")
    expect(page.locator("#msg")).to_have_text("Победа!")
    page.locator("#start").click()
    expect(page.locator("#place")).to_contain_text("Этаж 1/5")
    print("Five floors, victory and replay passed")


with sync_playwright() as playwright:
    browser = getattr(playwright, os.getenv("BROWSER", "chromium")).launch(
        executable_path=os.getenv("BROWSER_PATH")
    )
    page = browser.new_page(has_touch=True)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    for dimensions in [(320, 568), (390, 844), (844, 390), (768, 1024),
                       (1024, 768), (1366, 768)]:
        check_controls(page, *dimensions)
    check_floors(page)
    browser.close()
    assert not errors, errors
