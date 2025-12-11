# Insomnia

- Get Request
- Collection (Folders of the requests)
- Base Environment --> Shared Varaibles between Requests like (API Key ,etc.)
- GEt Request -> Query Parameter
- Test Script for a Request

## Two Test Cases for Single GET Request (After Response)
1. Check Return Sponse Code == 200 
2. Check the Content of the Return JSON is single keys have certain values

~~~js

// Test Case 1 

insomnia.test('Check if status is 200', () => {
    insomnia.expect(insomnia.response.code).to.eql(200);
});


// Test Case 2
insomnia.test("Validate OpenWeather API Response", () => {
    // Parse the response JSON
    const data = insomnia.response.body ? JSON.parse(insomnia.response.body) : {};

    // 1. Check HTTP status code
    insomnia.expect(insomnia.response.code).to.eql(200);

    // 2. Check that the cod field in JSON is 200
    insomnia.expect(data.cod).to.eql(200);

    // 3. Check that the city name is Aachen
    insomnia.expect(data.name).to.eql("Aachen");

 
    // 6. Check that temperature is a number
    insomnia.expect(data.main.temp).to.be.a("number");

    // 7. Optional: Check coordinates
    insomnia.expect(data.coord.lon).to.eql(6.0834);
    insomnia.expect(data.coord.lat).to.eql(50.7766);

 
});


 