import axios from 'axios'

export const getInventory = () => axios.get('/api/inventory')
export const getForecast = () => axios.get('/api/forecast')
export const getAlert = () => axios.get('/api/alert')
export const getTransfer = () => axios.get('/api/transfer')
