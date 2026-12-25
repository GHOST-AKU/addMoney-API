export default {
  fetch(request) {
    const path = new URL(request.url).pathname;
    const match = path.match(/^\/addMoney\/(0|[1-9]\d*)$/);

    if (request.method === "POST" && match) {
      return new Response(match[1], {
        headers: {
          "Content-Type": "application/json",
          "Access-Control-Allow-Origin": "*"
        }
      });
    }

    return new Response("Program the universe. Get money.");
  }
};
