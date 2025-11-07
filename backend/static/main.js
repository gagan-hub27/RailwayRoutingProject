document.getElementById('routeForm').addEventListener('submit', function(e) {
  e.preventDefault();
  const start     = document.getElementById('start').value.trim();
  const goal      = document.getElementById('goal').value.trim();
  const algorithm = document.getElementById('algorithm').value;

  const url = `/route?start=${encodeURIComponent(start)}&goal=${encodeURIComponent(goal)}&algorithm=${encodeURIComponent(algorithm)}`;

  fetch(url)
    .then(response => response.json().then(data => {
      if (!response.ok) {
        throw new Error(data.error || 'Unknown error');
      }
      return data;
    }))
    .then(data => {
      const dep  = data.departure_time         || '';
      const arr  = data.arrival_time           || '';
      const routeStr = (data.route || []).join(' → ');
      const delay = data.delay_time            !== undefined ? data.delay_time : '';

      const currBody  = document.querySelector('#currentRouteTable tbody');
      currBody.innerHTML = `<tr>
        <td>${start}</td><td>${goal}</td><td>${dep}</td><td>${arr}</td><td>${routeStr}</td><td>${delay}</td>
      </tr>`;

      const optBody   = document.querySelector('#optimalRouteTable tbody');
      if (data.optimal_route) {
        const optDep      = data.optimal_departure_time || '';
        const optArr      = data.optimal_arrival_time   || '';
        const optRouteStr = (data.optimal_route || []).join(' → ');
        const optDelay    = data.optimal_delay_time     !== undefined ? data.optimal_delay_time : '';
        optBody.innerHTML = `<tr>
          <td>${start}</td><td>${goal}</td><td>${optDep}</td><td>${optArr}</td><td>${optRouteStr}</td><td>${optDelay}</td>
        </tr>`;
      } else {
        optBody.innerHTML = `<tr><td colspan="6">No optimized data</td></tr>`;
      }

      document.getElementById('resultOutput').textContent = JSON.stringify(data, null, 2);
    })
    .catch(err => {
      document.getElementById('resultOutput').textContent = `Error: ${err.message}`;
    });
});
