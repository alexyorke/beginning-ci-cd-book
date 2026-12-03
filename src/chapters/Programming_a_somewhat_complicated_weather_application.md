## Programming a somewhat complicated weather application

This section explores CI/CD through the practical lens of building a sophisticated weather application. We'll dissect key features and demonstrate structuring a CI/CD pipeline using GitHub Actions.

Imagine wearing a project manager's hat and envisioning potential features for our weather application:

- Displaying precipitation data for user-specified locations

- Zoom functionality for map visualization

- Backend database for storing updated weather information

- REST API to serve data to the front-end

- Geolocation service to convert addresses to coordinates

- Caching mechanisms for performance optimization

- Historical precipitation data for a comprehensive user experience

- Pipeline feasibility for regenerating weather map tiles

**Key Features and Development Strategy:**

1\. **Interactive World Map:** Our primary interface is a world map, designed to be interactive, allowing users to zoom into specific areas without reloading the entire map. We will be using the public open street map server for now but will show how you can self host it, including load balancing strategies.

2\. **Weather Forecast Integration:** We will integrate real-time weather forecasting, beginning with current temperature displays at specific locations. This involves creating map overlays to show temperature variations across regions simultaneously.First, however, we're just going to get the temperature of our location.

3\. **Enhanced Map Visualization:** The map will also display various weather parameters, such as wind speeds and temperature gradients. Given the potential for high user traffic, especially in densely populated areas like India, implementing load balancing and data compression strategies, such as vector tile maps, will be crucial.

5\. **Usage Analytics:** Collecting data on user interactions with the map will provide insights to refine backend processes and enhance data visualization and user engagement on the platform.

**Application Hosting and User Engagement:**

- User features will include account creation and subscription to event forecasts. A backend batch job will manage notifications through a queuing system, supporting large-scale user notifications with email tracking.

![](./images/image62.png)

[Interactive weather maps - OpenWeatherMap](https://openweathermap.org/weathermap?basemap=map&cities=false&layer=temperature&lat=30&lon=-20&zoom=3)

Here's an overview of our application architecture.

![](./images/image24.png)

Creating a new weather application using React involves several steps, from setting up your development environment to deploying the application. This book is not, of course, about how to learn React, so I won't be going into very much detail about how this React code actually works.

The first step is to provision a local development environment, enabling a quick feedback loop. This ensures immediate testing of changes, such as adding text to a weather application and seeing updates appear almost instantly in the React application.

You will have four different environments, each with a commonly used abbreviation. We will name some of the resource groups using these abbreviations as suffixes.

---

**Environment Number** **Full Name** **Common Abbreviation**

---

1 Local Development Local or Dev

2 Integration INT

3 Pre-production PPE

4 Production Prod

---

Naming conventions

There are a lot of things that you will need to name, such as pipelines, and other resources. Therefore, it is helpful to use a consistent naming scheme to make it easier to identify those resources.

[Define your naming convention - Cloud Adoption Framework \| Microsoft Learn](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/azure-best-practices/resource-naming)

![](./images/image54.png)

Let's call the resource type CDP and the workload is our weather application.

It should therefore be prefixed with cdp-weather-web-prod

This provides a nice name we can use later and helps us inventory and group our resources, making it clear which resource is assigned to what.

### Step 1: Set Up Your Development Environment

1\. **Install Node.js and npm:**

- Visit [Node.js's website](https://nodejs.org/) and download the installer for your operating system. This will also install npm (Node Package Manager) which is essential for managing JavaScript packages.

- To verify the installation, run `node -v` and `npm -v` in your terminal or command prompt. **This should display the current versions of Node.js and npm installed. Keep a note of this as you'll need it for later.**

2\. **Install a Code Editor:**

- A code editor will help you to write your code more efficiently. [Visual Studio Code](https://code.visualstudio.com/) is a popular choice among developers because it supports JavaScript and React out of the box, along with many useful extensions.

### Installing Git

**Windows:**

1\. **Download the Installer:**

- Visit the official Git website: [Git Downloads](https://git-scm.com/downloads).

- Click on "Windows" to download the latest version of Git for Windows.

2\. **Run the Installer:**

- Once the download is complete, open the installer.

- Proceed through the installation wizard. You can accept the default settings, which are suitable for most users. However, you may choose to customize the components to install, the default editor for Git, and other options depending on your preference.

3\. **Verify Installation:**

- Open Command Prompt (cmd) and type `git --version`. This command will display the installed version of Git if the installation was successful.

**macOS:**

1\. **Install using Homebrew (recommended):**

- Install Homebrew using the current instructions on its official website, after reviewing the installer and its requirements.


- Once Homebrew is installed, install Git by typing:

```

brew install git

```

2\. **Verify Installation:**

- In the Terminal, type `git --version` to confirm that Git is installed.

**Linux:**

1\. **Install Git:**

- Open a terminal.

- For Debian/Ubuntu based distributions, use:

```

sudo apt-get update

sudo apt-get install git

```

- For Fedora, use:

```

sudo dnf install git

```

- For other distributions, use the package manager accordingly.

2\. **Verify Installation:**

- Type `git --version` in the terminal to check the installed version.

### Installing GitHub Desktop (optional)

**Windows and macOS:**

1\. **Download GitHub Desktop:**

- Visit the GitHub Desktop download page: [GitHub Desktop](https://desktop.github.com/).

- Click on the download link for Windows or macOS, depending on your operating system.

2\. **Install GitHub Desktop:**

- **Windows:**

- After downloading, run the GitHub Desktop setup file.

- Follow the installation instructions to complete the setup.

- **macOS:**

- Open the downloaded `.dmg` file and drag the GitHub Desktop application to your Applications folder.

3\. **Verify Installation:**

- Open GitHub Desktop. The application should launch and prompt you to log in with your GitHub credentials.

4\. **Setup GitHub Desktop:**

- After logging in, you can configure GitHub Desktop to connect with your GitHub repositories. You can clone existing repositories, create new ones, or add local repositories.

When you install Git, it typically comes with a tool called Git Credential Manager, which helps with authentication. If you're working in an interactive shell, you might see a pop-up from this tool when you try to access a repository. In a more basic command prompt environment, without a graphical interface, you'll need to follow specific instructions for accessing GitHub repositories. These instructions could involve pasting a link into a web browser or registering a device, using OAuth for authorization.

While you have the option to use a personal access token (PAT) for authentication, it's generally not recommended due to security risks, such as potential leaks and the extended lifespan of tokens. If you must use a PAT, consider setting its expiration to one week or less and arranging for it to be renewed periodically to enhance security.

![](./images/image78.png)

First, ensure that you have cloned your GitHub repository to your local machine. Haven't made a repository yet? Then create one by creating a GitHub account and then creating a new repository, then cloning it locally.

Once you have the repository locally, create and switch to a new branch. You could name this branch something indicative of its purpose, such as "initial-commit" or "first-commit." Here's how you can do this using Git commands:

```bash

git checkout -b initial-commit

```

This command creates a new branch named "initial-commit" and checks it out, so you can start adding your changes to this branch. Do all of the following commands within the repository.

Run the following commands in that repository.

### Step 2: Create a New React Application

Make sure that you have at least NPM 10.8.0 installed. You can update it by typing npm install -g npm@10.8.0 or whatever the latest version is.

1\. **Use Create React App:**

- Open your terminal or command prompt.

- Run the following command to create a new React application named `weather-app`:

```bash

npx create-react-app weather-app

```

- This command sets up a new React project with all the necessary build configurations.

2\. **Navigate into your project directory:**

- Change into the newly created project directory with `cd weather-app`.

### Step 3: Run the React Application

- Inside the project directory, start the development server by running:

```bash

npm start

```

- This command runs the app in development mode. Open `http://localhost:3000` to view it in the browser. The page will reload if you make edits.

### Step 4: Integrate Weather Data

1\. **Choose a Weather API:**

- For real-time weather data, you can use APIs like [OpenWeatherMap](https://openweathermap.org/) or [WeatherAPI](https://www.weatherapi.com/). You will need to sign up and obtain an API key.

2\. **Install Axios:**

- While you can use the native `fetch` API, Axios makes it easier to perform API requests. Install Axios by running:

```bash

npm install axios

```

A browser application cannot keep an API secret: any `REACT_APP_` value is embedded in the client bundle. Keep the weather-provider credential on a backend or API gateway, and have the browser call a controlled endpoint such as `/api/weather`. Configure that endpoint to request metric units from the provider, authenticate and rate-limit callers as appropriate, and return only the data the UI needs.

The following component assumes that `/api/weather?city=London` already exists and returns a JSON object containing `name`, `main.temp` in Celsius, and a `weather` array. Configure a development proxy or use the backend's configured origin when running locally; the component alone does not create that endpoint.

Create `src/Weather.js`:

```jsx
import React, { useState, useEffect } from 'react';
import axios from 'axios';

function Weather() {
  const [weather, setWeather] = useState(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    const controller = new AbortController();
    axios.get('/api/weather', { params: { city: 'London' }, signal: controller.signal })
      .then(response => setWeather(response.data))
      .catch(err => {
        if (!axios.isCancel(err)) setError(true);
      });
    return () => controller.abort();
  }, []);

  if (error) return <p>Unable to load weather.</p>;
  if (!weather) return <p>Loading weather...</p>;
  return (
    <div>
      <h1>{weather.name}</h1>
      <p>Temperature: {weather.main.temp}°C</p>
      <p>Condition: {weather.weather[0].description}</p>
    </div>
  );
}

export default Weather;
```

### Step 5: Include the Weather Component in Your App

- Open `src/App.js`.

- Import and use your `Weather` component:

```jsx

import React from 'react';

import Weather from './Weather';

function App() {

return (

<div className="App">

<header className="App-header">

<h1>Weather App</h1>

<Weather />

</header>

</div>

);

}

export default App;

```

Restart the development server after changing its configuration.

To test your application locally, begin by running the following commands in your terminal:

1\. **Build the Application**:

```bash

npm run build

```

For Create React App, this command outputs the production files to the `build` folder. Inside, you'll find several new files, including an `index.html` file, potentially some CSS files, and JavaScript files.

2\. **Start the Application**:

```bash

npm run start

```

When the backend endpoint is configured and reachable, the application should display the returned weather. If the endpoint is missing or the provider request fails, it displays an error.

Never commit API keys or expose them in client-side bundles. Secret scanning can detect some credentials, but coverage and revocation vary by provider; it is not a guarantee. If a key is exposed, revoke or rotate it and investigate its use.

A backend or gateway can retrieve provider credentials at runtime from a service such as Azure Key Vault. Restrict access to that secret and protect the endpoint; keeping the key off the client does not by itself prevent abusive requests.

If you have an existing API consider using the Azure API Management Service. This service acts as a wrapper for existing APIs, adding valuable features such as authentication, rate limiting, quota management, and URL rewriting. In particular, we will leverage the URL rewriting capability to automatically append the API key and secret from the Key Vault to requests on our backend. The provider key stays on the gateway, but callers may still abuse the endpoint. Protect it with authentication and rate limits, and avoid logging secret-bearing upstream URLs.

Here's how to set this up using Azure API Management Service:

1\. **Create a New API Management Service**: Begin by creating a new resource group, for instance, named 'CI-CD-Book-int' in the East US region. Name the resource as desired, such as 'My API Management Service', and fill in the organization name and administrative email according to your requirements. Choose the 'Developer' pricing tier.

2\. **Manage Identity**: In the 'Manage Identity' tab, enable the system-assigned managed identity to allow your API Management Service access to the Azure Key Vault. This setup requires configuring Azure Role-Based Access Control (RBAC) rules to establish the necessary permissions.

3\. **Installation**: Once all settings are configured, proceed to the 'Review + Install' tab and initiate the creation of your API Management Service.

5\. **Configure API and Testing**: In the API Management Service:

- Go to 'APIs' and create a new HTTP API, such as a 'Get Weather'.

- The endpoint is just "/".

- Initially, use `https://httpbin.org` for testing to ensure the setup is correct.

- Select "Test" tab and then "Send". You should get a 200 OK response containing the content of the httpbin website homepage.

6\. **Key Injection and Endpoint Configuration**: Adjust the backend settings to append the API key to incoming requests:

- Modify the service URL to `https://httpbin.org/anything` and save the changes.

In the below example, use the pretend API key listed below. This is because we are just testing our endpoint with a public server and we don't want to leak our actual API key.

Add the following policy to the inbound request:

```
<!--

- Policies are applied in the order they appear.

- Position <base/> inside a section to inherit policies from the outer scope.

- Comments within policies are not preserved.

-->

<!-- Add policies as children to the <inbound>, <outbound>, <backend>, and <on-error> elements -->

<policies>

<!-- Throttle, authorize, validate, cache, or transform the requests -->

<inbound>

<base />

<set-backend-service base-url="https://httpbin.org/anything" />

<set-query-parameter name="api-key" exists-action="override">

<value>12345678901</value>

</set-query-parameter>

</inbound>

<!-- Control if and how the requests are forwarded to services -->

<backend>

<base />

</backend>

<!-- Customize the responses -->

<outbound>

<base />

</outbound>

<!-- Handle exceptions and customize error responses -->

<on-error>

<base />

</on-error>

</policies>
```

At select save, then go back to the Test tab and then we run the request. You should get the following response or something very similar to it.

The response includes the fake key in its query arguments, for example:

```json
{ "args": { "api-key": "12345678901" } }
```

Never send a real credential to this test service or include subscription keys and other request headers in published examples.

To ensure proper setup, start by creating a new Azure Key Vault and add a fake API key initially. This approach helps verify system functionality without exposing your real API key, especially since HttpBin is not secure for testing on a public website. Once you confirm that the system works as expected with the fake key, replace it with the actual API key. Additionally, update the endpoint to point to the actual weather API. Before using a real key, change the backend to the actual weather provider over HTTPS and ensure neither logs nor responses expose the key. Then conduct an end-to-end test.

Here's how to do that.

**Setting Up a New Azure Key Vault**

1\. **Create the Key Vault**:

- Navigate back to your resource group, specifically the CI-CD-Book-int one.

- Click on "Create New Azure Resource", search for "Key Vault", and select it.

- Name your Key Vault as "CI_CD_Book_KV" and leave the default settings intact.

- Proceed to create the vault by clicking on "View and Create", then "Create".

2\. **Configure Access Permissions**:

- After creation, go to "Access Control (IAM)" on the left-hand side of the Key Vault.

- Click "Add Role Assignment", search for "Key Vault Administrator", and add yourself by selecting your user profile.

- Review and confirm the role assignment.

3\. **Manage Secrets**:

- Once access is granted, navigate to the "Secrets" tab within the Key Vault.

- Click on "Generate or Import" to create a new secret. For instance, name it "weather-API-key" and set its value to "5934672295", then create the secret.

**Integrating Key Vault with API Management Service**

1\. **Link the Key Vault to API Management**:

- In your API Management Service, locate the "Named Values" option under the subscriptions section.

- Add a new named value titled "weather-api-key" with the type set to "Key Vault".

- Select the "CICD Key Vault" and link the "weather-API-key" as the secret.

- Set the identity as the system assigned managed identity and save your changes.

- Confirm when prompted about adding the Key Vault secret User role to the IAM of this KV.

2\. **Update API Policy**:

- Navigate to "APIs", select the "Weather API", and go to "Get Weather".

- Edit the policy using the policy editor. Insert the named value by typing "{{weather-api-key}}" into the appropriate field to dynamically insert the API key into API requests.

- Save your changes.

For this test, keep the named value fake. The following policy sends it to the public httpbin service; never use a real secret with this backend:

```
<!--

- Policies are applied in the order they appear.

- Position <base/> inside a section to inherit policies from the outer scope.

- Comments within policies are not preserved.

-->

<!-- Add policies as children to the <inbound>, <outbound>, <backend>, and <on-error> elements -->

<policies>

<!-- Throttle, authorize, validate, cache, or transform the requests -->

<inbound>

<base />

<set-backend-service base-url="https://httpbin.org/anything" />

<set-query-parameter name="api-key" exists-action="override">

<value>{{weather-api-key}}</value>

</set-query-parameter>

</inbound>

<!-- Control if and how the requests are forwarded to services -->

<backend>

<base />

</backend>

<!-- Customize the responses -->

<outbound>

<base />

</outbound>

<!-- Handle exceptions and customize error responses -->

<on-error>

<base />

</on-error>

</policies>
```

After changing the gateway backend to the real weather provider, configure its operation to forward the requested location and metric units, and arrange for the frontend’s `/api/weather` route to reach that operation. The httpbin policy above is only a connectivity test; it does not provide weather data.

You should be able to send a sample request to our API in the API Management service and you should be able to get a response back from the weather application.

After you've verified that everything is working, commit all changes and push to your branch.

If you're using a different cloud provider and don't have an API management service you can develop a custom application using C# or any other programming language of your choice. This application would consume the Key Vault at runtime through a managed identity. This method grants you greater control over the response processing and other aspects of API interaction because you are directly manipulating the code.

#### Tests

We are going to refactor the code a bit more to make it more modular. While it is possible to say that we are making it more testable, testing isn't a means to an end. Currently, the weather is loaded via useEffect. This is not very modular and couples the act of retrieving the weather with how it is rendered. If you want to change a single thing about the weather, then you have to change how it is displayed. This makes it difficult for multiple people to work on the application, as well as with feature flags because it is coupled to how it is displayed.

Let's do a small refactor and see how we can write some tests.

To write effective tests for the `Weather` component and to make the application more testable, we need to structure our code in a way that is easier to isolate and verify individual parts. Here are some improvements and test examples for the component:

### Improving Code Structure for Testing

1. **Decouple Data Fetching from Component Rendering:** 
 Extract the logic that fetches data from the API into a separate function or custom hook. This separation makes it easier to test the fetching logic independently from the component's rendering logic.

2. **Use Environment Variables Judiciously:** 
 Ensure environment variables are used properly and securely, especially when building and testing. Keep provider credentials on the server or gateway, never in browser environment variables or bundles.

3. **Error Handling:** 
 Add more robust error handling and loading state management to improve user experience and make testing these states easier.

### Refactored Component Code

Here's an example of how you could refactor the `Weather` component to make it more testable:

```jsx
import React, { useState, useEffect } from "react";
import axios from "axios";

// Data fetching logic extracted to a custom hook
function useWeather() {
  const [weather, setWeather] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetchWeather() {
      try {
        const response = await axios.get("/api/weather", {
          params: { city: "London" },
        });
        setWeather(response.data);
        setLoading(false);
      } catch (error) {
        setError(error);
        setLoading(false);
      }
    }

    fetchWeather();
  }, []);

  return { weather, loading, error };
}

function Weather() {
  const { weather, loading, error } = useWeather();

  if (loading) return <p>Loading weather...</p>;
  if (error) return <p>Error fetching weather</p>;

  return (
    <div>
      <h1>{weather.name}</h1>
      <p>Temperature: {weather.main.temp}°C</p>
      <p>Condition: {weather.weather[0].description}</p>
    </div>
  );
}

export default Weather;
```

### Writing Tests

Here are some test examples using Jest and React Testing Library:

```javascript
import { render, screen, waitFor } from "@testing-library/react";
import axios from "axios";
import Weather from "./Weather";

jest.mock("axios");

describe("Weather Component", () => {
  test("renders weather data successfully", async () => {
    const mockWeatherData = {
      data: {
        name: "London",
        main: { temp: 15 },
        weather: [{ description: "Cloudy" }],
      },
    };

    axios.get.mockResolvedValue(mockWeatherData);

    render(<Weather />);

    await waitFor(() => expect(screen.getByText("London")).toBeInTheDocument());
    expect(screen.getByText("Temperature: 15°C")).toBeInTheDocument();
    expect(screen.getByText("Condition: Cloudy")).toBeInTheDocument();
  });

  test("shows loading initially", () => {
    render(<Weather />);
    expect(screen.getByText("Loading weather...")).toBeInTheDocument();
  });

  test("handles errors in fetching weather", async () => {
    axios.get.mockRejectedValue(new Error("Failed to fetch"));
    render(<Weather />);
    await waitFor(() =>
      expect(screen.getByText("Error fetching weather")).toBeInTheDocument()
    );
  });
});
```

### Additional Considerations

- For production, consider implementing a backend service to handle API requests. This service can secure your API keys and manage the data before sending it to the frontend.
- Implement continuous integration (CI) to run these tests automatically when changes are made to the codebase.

If you were to run npm run test locally, you should see that all tests pass.

Now that we verified our changes locally, we can now set up the pipeline to see if those changes can be verified with a pipeline instead.

# Making the Pipeline Build and Test Our Code

The current pipeline merely prints "hello world" and does not inspire confidence in the build artifacts. Let’s update it to perform meaningful tasks like installing dependencies, building, and testing the project. Edit your main YAML file with the following content:

```yaml
name: Build client app
on:
  workflow_dispatch:
  pull_request:
  push:
    branches: [main]
jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20' # Choose a version supported by your project.
          cache: npm
      - name: Install dependencies
        run: npm ci
      - name: Build the project
        run: npm run build
      - name: Test the project
        run: npm test -- --watch=false
      - name: Upload artifacts
        uses: actions/upload-artifact@v4
        with:
          name: my-artifact
          path: build/
```

**Workflow Steps Explanation:**

1. **Checkout Step:** 
 Uses `actions/checkout@v4` to clone your repository and set the working directory.

2. **Node Version Setup:** 
 Sets up the Node.js version chosen for your project.

3. **Dependency Installation:** 
 Installs project dependencies with `npm ci`.

4. **Build and Test:** 
 Runs the build and test commands (`npm run build` and `npm run test`).

5. **Artifact Upload:** 
 Uses `actions/upload-artifact` to preserve build artifacts (since the runner is ephemeral).

After updating, push the commit to your branch and create a pull request. The build will run; configure branch protection or a ruleset to require its successful status before merging.

---

# Additional Considerations

**Artifacts:** 
In the current setup, the build server is wiped clean after each run, which means build artifacts are lost unless explicitly saved. Use the `actions/upload-artifact` action to preserve these artifacts for later deployment or verification.

**Note on Non-Compiled Projects:** 
Some projects (e.g., Python applications) might not generate traditional output files. In such cases, the source code itself (minus configuration files) may be considered the artifact.

**Security Note:** 
When using actions from the GitHub Marketplace (e.g., `actions/checkout@v2`), be aware that version tags like "V2" are mutable. To reduce risk:

- Minimize reliance on public actions.
- Reference actions by specific commit hashes rather than mutable tags.

---

# Accessing Artifacts Manually

To download artifacts from a GitHub repository:

1. **Navigate to Your Repository:** Log into GitHub and open your repository.
2. **Access Actions:** Click the "Actions" tab to view workflow runs.
3. **Select a Workflow Run:** Click on the desired run.
4. **Find Artifacts:** Scroll to the "Artifacts" section at the bottom of the page.
5. **Download Artifacts:** Click the artifact name to download a ZIP file containing the artifacts.

![](./images/image14.png)

---

# Deployment and Release Strategies

Deployment involves transferring build artifacts from the artifact repository to a customer-accessible server. In our workflow, after uploading the app artifacts, we can create a deployment pipeline. Note that deployment does not necessarily mean immediate customer visibility—a feature may be hidden behind feature flags.

**Key Points:**

- **Stable Artifacts:** 
 Once created, do not rebuild artifacts. Rebuilding undermines confidence in the CI pipeline.

- **Infrastructure as Code (IaC):** 
 Consider using tools like Azure Bicep templates for managing infrastructure. This approach is more manageable and scalable than manual portal setups.

### Deployment Options

- **Static Websites:** 
 For simple sites (HTML, CSS, JavaScript), using an Azure Storage Account and a Content Delivery Network (CDN) can be cost-effective and scalable.

- **Server-Side Applications:** 
 For applications that require backend processing, consider Docker containers or other server infrastructures.

---

# Setting Up Deployment with Azure

Below are the initial steps to deploy a static website using an Azure Storage Account and a CDN.

### Step 1: Install Azure CLI

Ensure that the [Azure CLI](https://docs.microsoft.com/en-us/cli/azure/install-azure-cli) is installed on your computer.

### Step 2: Log in to Azure

Open your terminal or command prompt and run:

```bash
az login
```

Follow the on-screen instructions to log in to your Azure account.

### Step 3: Create a Storage Account

- **Navigate to Storage Accounts**: In the Azure portal, click on "Create a resource" and search for "Storage Account".

- **Set Up Basic Details**:

- Choose a subscription and select the existing resource group.

- Enter a unique name for your storage account.

- Select a region close to your target audience to minimize latency.

- Choose "Standard" performance, which is adequate for static content.

- Select "StorageV2 (general purpose v2)" for the account type, as it supports static website hosting.

- **Review and Create**: Review your settings and create the storage account.

### Step 4: Enable Static Website Hosting

- **Configure Static Website**:

- After your storage account is created, go to its overview page.

- Navigate to the "Static website" settings under the "Data management" section.

- Enable static website hosting by selecting "Enabled".

- Specify "index.html" as the index document name and "404.html" as the error document path.

Consider disabling shared-key access after confirming that all clients support Microsoft Entra ID authentication. Storage account keys are powerful shared credentials; the example below uses a federated identity instead.

![](./images/image8.png)

In the Storage account, navigate to either the Access Management tab or the Access Control (IAM) tab. Add yourself as a Storage Account Contributor and a Storage Blob Data Contributor at the storage account level.

![](./images/image86.png)

Sample HTML file with just some trivial contents, for example the text Hello world.

#### Example:

To upload an HTML file named `index.html` from your local machine to the '\$web` container in your storage account, use:


```bash
az storage blob upload --auth-mode login --account-name cicdbookweb --container-name '$web' --name index.html --file /local/path/to/index.html
```


### Step 7: Verify Upload

Confirm that your file has been successfully uploaded to the blob container:

```bash

az storage blob list --auth-mode login --account-name cicdbookweb --container-name '$web' --output table

```

### Step 8: Set Up Azure CDN for Faster Content Delivery

- **Create a CDN Profile**:

- Go to the Azure portal, click on "Create a resource", find and select "CDN".

- Choose or create a CDN profile and select a supported pricing tier. Configure its origin to use the storage account’s static website endpoint, then review and create it.

![](./images/image27.png)

- **Deployment**: Note that it may take some time for the CDN to propagate globally.

Select review plus create.

### Step 9: Access Your Deployed Site

- **Site URL**:

- Once the CDN is fully deployed, use the CDN endpoint URL to access your website, available in the CDN endpoint settings in the Azure portal.

- If you have configured a custom domain, use that URL instead.

![](./images/image52.png)

You navigate to the host and the previous screenshot that you should see your sample HTML file.

![](./images/image76.png)

Create a new workflow at .github/workflows/deploy.yml and insert the following content:

- Add a GitHub Actions workflow file to handle deployment:


The following example downloads the artifact from a completed run of the `Build client app` workflow. It assumes the build uploaded an artifact named `my-artifact` and the repository has access to the configured storage account.

```yaml
name: Deploy to Azure Storage
on:
  workflow_run:
    workflows: [Build client app]
    types: [completed]
permissions:
  actions: read
  contents: read
  id-token: write
jobs:
  deploy:
    if: ${{ github.event.workflow_run.conclusion == 'success' && github.event.workflow_run.event == 'push' }}
    runs-on: ubuntu-latest
    steps:
      - name: Download build artifact
        uses: actions/download-artifact@v4
        with:
          name: my-artifact
          path: path/to/artifacts
          github-token: ${{ secrets.GITHUB_TOKEN }}
          run-id: ${{ github.event.workflow_run.id }}
      - name: Sign in to Azure with a federated identity
        uses: azure/login@v2
        with:
          client-id: ${{ vars.AZURE_CLIENT_ID }}
          tenant-id: ${{ vars.AZURE_TENANT_ID }}
          subscription-id: ${{ vars.AZURE_SUBSCRIPTION_ID }}
      - name: Upload to Azure Blob Storage
        run: az storage blob upload-batch --auth-mode login --account-name cicdbookweb --source path/to/artifacts --destination '$web' --overwrite
```

- **Secure Your Workflow**:

- Configure an Entra application or managed identity with a GitHub federated credential for this workflow and grant it Storage Blob Data Contributor on the target account. Set the three repository variables to the corresponding IDs. Restrict the federated credential to trusted repository and branch or environment claims.

Now if you go to the URL corresponding to the Azure CDN, potentially after 5 or 6 minutes for the CDN refresh, you should see your React application along with the weather app.

This approach works fairly well for simple projects, but it can become complex when managing multiple workflows. Currently, we have two distinct workflows: one that automatically deploys when changes are pushed to the main branch, and another that runs on pull requests to ensure confidence in the artifacts. The challenge arises in tracking which version or application is in production due to these separate workflows. It becomes unclear, for instance, after a pull request is merged into the main branch, which environment the application is currently in or if it's ready for QA.

To address this, GitHub offers features like jobs and environments that help structure workflows more clearly. These tools enable you to track your application's progression through its entire lifecycle in a visible and organized manner. This is crucial when multiple team members are committing to pull requests, potentially creating chaos without a clear order. Implementing structured workflows ensures you can easily identify which version is being tested and what is moving to the next stage.

### Jobs and environments

Before we explore GitHub workflows, it's essential to understand the basics like jobs and environments. These elements are critical for structuring effective workflows, especially as we deploy our weather application. A clear grasp of these elements ensures that the workflow accurately reflects the application's current stage---whether it's integration, pre-production, or production. This clarity is vital for tracking feature releases and maintaining transparency about the status of ongoing changes.

Let's start with jobs.

Jobs in workflows are crucial for managing transitions between different stages and incorporating manual approval processes. Each job operates as an independent unit within a workflow, running on its own virtual machine or container and consisting of multiple steps. This independence allows for clear demarcation points where manual approvals can be inserted, with the ability to pause for up to 30 days without any ongoing computation.

Now, what are environments?

Environments in GitHub Actions enhance the deployment process by grouping jobs into distinct stages. This grouping not only helps in managing the deployment process more effectively but also conserves resources by pausing the workflow between stages, providing a unified and controlled view of the deployment pipeline.

Environments are particularly useful in complex workflows where multiple stages are involved, such as moving from integration to pre-production and then to production, facilitating a seamless transition and effective management throughout the deployment process.

**Aside start**

Workflow Structure and Naming:

- Use concise job names (ideally under 18 characters) for clear visibility in the GitHub interface.

- Run independent jobs in parallel, but make deployment depend on the successful build it deploys.

Example Workflow:

- Our workflow employs two jobs: "build" and "deploy". "Build" handles tasks like software compilation, while "deploy" manages security scans and deployment. Artifacts from "build" are passed to "deploy," ensuring isolated environments.

Efficient Deployment Strategies:

- Splitting workflows: Deploy to staging in one workflow, then trigger a separate workflow for production deployment after review.

- Creating separate jobs for each task can introduce overhead and complicate environment variable management by requiring broader scoping, potentially increasing security risks. It also involves repeatedly uploading and downloading artifacts, adding complexity. Additionally, while jobs can be parallelized, this may not always align with your script's structure. Organizing a script into multiple jobs can obscure the workflow's overall structure, making it difficult to understand dependencies and parallelization opportunities.

- Jobs allow for precise scoping of environments to specific tasks. For instance, if you have a production environment variable like a GitHub PAT, you can restrict its access to only the necessary steps. By assigning this variable to a particular job, such as deployment, you prevent unrelated jobs, like a "prepare cache" step that doesn't require production credentials, from accessing it. This ensures that production credentials are confined to the relevant job, enhancing security.

**Aside end**

Let's get this set up and show how you can use jobs and environments to create a pipeline to production, including manual approval stages.

```yaml
jobs:
  build:
    runs-on: "ubuntu-latest"
    name: "Build" # this is optional
    steps:
      - name: "Checkout code"
        uses: "actions/checkout@v2"
      - name: "Install dependencies and build"
        run: |
          npm install
          npm run build

  test:
    runs-on: "ubuntu-latest"
    steps:
      - name: "Checkout code"
        uses: "actions/checkout@v2"
      - name: "Install dependencies and test"
        run: |
          npm install
          npm test
```

That workflow is displayed as follows.

![](./images/image47.png)

The example above has independent build and test jobs; they may run concurrently. To make deployment wait for both, add a deploy job with `needs: [build, test]`.

There are few reasons why this is helpful. First, it is very clear from a glance which job(s) have succeeded and which were not executed. For example, if the build step failed, then the deploy wouldn't have succeeded. You can click on build to see its logs, just for its steps. The other reason is it is clear of the status of the deployment, and where the build currently exists. So, for example, say you do a deployment, then everyone can see that it is in the staging phase, and has not yet been deployed to production yet.

If we make a bunch of jobs, and a bunch of dependencies (e.g., needs), then it will be getting a bit more complex. When we start to create more complex workflows, jobs will be a way to help group related tasks together, and to provide them with dependencies.

- ![](./images/image34.png)

- [Revert "Only evaluate own String/Number/Math methods" · babel/babel@9ec1cb5 (github.com)](https://github.com/babel/babel/actions/runs/6761970399)

This workflow setup allows you to specify inputs and set the release type. For instance, if you wish to deploy commits from your main branch to the staging environment, you can manually input this, ensuring deployment stops at staging. Alternatively, you can deploy directly to production, though it will pass through each environment requiring manual approvals. You must configure these approvals and designate who has the authority to advance to the next step, such as requiring manager approval to move from staging to production.

![](./images/image60.png)

You can select which environment you'd like as well.

run-name: Pipeline run by @\${{ github.actor }} looks very useful for tracking release progress

![](./images/image38.png)

To avoid concurrent deployments, configure a GitHub Actions concurrency group. A group permits at most one running and one pending run; a newer pending run can replace an older pending run, so it is not a FIFO queue.

You might want something like this,

```yaml
- name: Display release version
  run: echo "Deploying release version $RELEASE_VERSION"
```

Which can indicate which release is currently being deployed and where they are at.

Required reviewers and other environment protection rules depend on the repository’s visibility and GitHub plan. Check GitHub’s current environment documentation for eligibility and reviewer limits.

A typical scenario is to get QA to approve before it moves to the next stage. Let's show how to set up this sample scenario.

### Step 1: Define Environments in Your Repository

First, you need to set up environments in your GitHub repository where you can specify protection rules including manual approvals.

1\. **Navigate to Your Repository Settings**:

- Open your GitHub repository, go to "Settings" \> "Environments" (found in the sidebar under "Security").

2\. **Create a New Environment**:

- Click on "New environment".

- Name your environment (e.g., `staging`, `production`).

- Click "Configure environment".

3\. **Set Up Protection Rules**:

- Under "Environment protection rules", you can add required reviewers who must approve deployments to this environment.

- Add the GitHub users or teams eligible to approve deployments. GitHub requires approval from one of the configured reviewers.

- Where supported, configure other environment protection rules such as wait timers and deployment branch restrictions.

- Click "Save protection rules".

### Step 2: Update Your GitHub Actions Workflow

After setting up your environments with required approvals, you need to modify your GitHub Actions workflow to use these environments.

1\. **Edit Your Workflow File**:

- Go to your repository's `.github/workflows` directory.

- Open the YAML file for the workflow you want to add manual approvals to.

2\. **Add the Environment to Workflow Jobs**:

- Identify the job(s) in your workflow that should require approval before they run. Add the `environment` key to those jobs, specifying the name of the environment you configured.

Here's an example snippet:

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: production
      url: ${{ steps.deploy.outputs.url }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - name: Build and deploy
        id: deploy
        run: |
          npm run build
          # Replace this simulated URL with the actual deployment result.
          echo "url=https://example.com" >> "$GITHUB_OUTPUT"
```

### Step 3: Commit and Push Changes

After editing your workflow file:

- Commit the changes: Provide a commit message that clearly states you've added environment protections with manual approvals.

- Push the commit to your branch.

### Step 4: Trigger the Workflow

Push or merge a commit that triggers the modified workflow. If the workflow accesses a job that uses the protected environment:

- The job will pause, and GitHub will require the specified approvers to review and approve the run.

- Go to the "Actions" tab of your repository to see the pending approval.

### Step 5: Approve the Workflow

- Authorized reviewers can go to the "Actions" tab, click on the workflow run, and then click "Review deployments".

- They can then approve or reject the deployment.

### Step 6: Monitor the Deployment

After approval, watch the workflow continue its execution. If you provided an output URL in the environment configuration, GitHub would link the deployment to this URL for easy access.

### Creating releases and "checkpoints"

In application development, a "release" marks the deployment stage where features become accessible to customers. This concept is crucial for tracking project progress, customer engagement, feature usage, and security updates. Releases also allow reverting to previous versions, though upgrading is generally preferred.

Managing releases can be complex. Determining version numbers, categorizing changes (major/minor), and meticulously documenting updates across files, documentation, what might break external libraries and customers, what changed and how to interpret those changes, and dependencies can be challenging. Manual processes are prone to errors, like forgetting version updates. This might also involve publishing your package to various repositories, all of which have their own requirements and the metadata must be correct to ensure compatibility with the developers.

GitHub Actions simplifies release management by tagging commits, auto-generating changelogs, and even refining commit messages into cohesive release notes, all within the deployment pipeline. You have to use one of the scripts or GitHub Actions below to do these releases as they do not occur automatically. Pre-release designations help track updates before production deployment.

There are two main ways to do versioning. One way is called SemVer (semantic versioning) which consists of a major, minor, and patch number. This is commonly used when developing APIs and libraries, as developers should be made aware of breaking changes.

The other way is an evergreen strategy, which involves using a continuous version, for example the git hash or the date. This is usually used for consumer facing applications, like Teams or Skype. There are some exceptions, for example, when considering a major redesign, you might use a major version (e.g., Teams v2.) When was the last time you thought about Chrome's version number? It sort of auto-updates using an ever-green version strategy.

There's many different actions and libraries that you can use to create versions. It's recommended to use a pre-built solution as managing version numbers and incrementing them can become complex quickly.

Interesting: [Release Flow: How We Do Branching on the VSTS Team - Azure DevOps Blog (microsoft.com)](https://devblogs.microsoft.com/devops/release-flow-how-we-do-branching-on-the-vsts-team/)

Here are just a few.

- [**[https://stackoverflow.com/a/69123272/220935]**](https://stackoverflow.com/a/69123272/220935)

- https://github.com/GitTools/GitVersion

- https://github.com/conventional-changelog/standard-version

- https://github.com/semantic-release/semantic-release

- https://github.com/dotnet/Nerdbank.GitVersioning

- https://github.com/adamralph/minver

- https://github.com/conventional-changelog/conventional-changelog

- https://github.com/googleapis/release-please

- https://github.com/changesets/changesets

- [https://github.com/release-it/release-it](https://github.com/release-it/release-it)
