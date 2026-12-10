
const fs = require("node:fs");
const { chromium } = require("playwright");
const AxeBuilder = require("@axe-core/playwright").default;

const baseURL = "http://127.0.0.1:8000";

const viewports = [
    {
        name: "desktop",
        width: 1440,
        height: 900
    },
    {
        name: "mobile",
        width: 390,
        height: 844
    }
];

const pages = [
    { name: "Login", path: "/accounts/login/" },
    { name: "Registration", path: "/accounts/register/" },
    { name: "Consultation", path: "/support/request/" }
];

async function auditPage(page, target, viewport) {
    const response = await page.goto(
        baseURL + target.path,
        { waitUntil: "load" }
    );

    if (!response || !response.ok()) {
        throw new Error(`Could not load ${target.name}`);
    }

    const results = await new AxeBuilder({ page })
        .withTags([
            "wcag2a",
            "wcag2aa",
            "wcag21a",
            "wcag21aa"
        ])
        .analyze();

    const horizontalOverflow = await page.evaluate(() => {
        return document.documentElement.scrollWidth >
            window.innerWidth;
    });

    return {
        page: target.name,
        viewport: viewport.name,
        passedRules: results.passes.length,
        horizontalOverflow,
        violations: results.violations.map(item => ({
            id: item.id,
            impact: item.impact,
            description: item.description,
            helpUrl: item.helpUrl,
            elements: item.nodes.map(node => node.target)
        }))
    };
}

async function main() {
    const browser = await chromium.launch({
        headless: true
    });

    const report = [];

    try {
        for (const viewport of viewports) {
            const context = await browser.newContext({
                viewport: {
                    width: viewport.width,
                    height: viewport.height
                },
                locale: "en-US"
            });

            const page = await context.newPage();

            try {
                for (const target of pages) {
                    report.push(
                        await auditPage(
                            page,
                            target,
                            viewport
                        )
                    );
                }
            } finally {
                await context.close();
            }
        }
    } finally {
        await browser.close();
    }

    fs.writeFileSync(
        "accessibility-report.json",
        JSON.stringify(report, null, 2)
    );

    for (const result of report) {
        console.log(
            `${result.page} (${result.viewport}): ` +
            `${result.violations.length} violations, ` +
            `overflow=${result.horizontalOverflow}`
        );
    }

    const total = report.reduce(
        (sum, item) => sum + item.violations.length,
        0
    );

    console.log(`Total reported violations: ${total}`);
    console.log("Accessibility audit report generated.");
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
