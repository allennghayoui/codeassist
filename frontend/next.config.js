/** @type {import('next').NextConfig} */

module.exports = {
  async redirects() {
    return [
      {
        source: '/',
        destination: '/courses',
        permanent: true,
      }
    ]
  }
}
