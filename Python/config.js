export async function ApiFetch() {
    try {
        const response = await fetch('/get_excuse');
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        return data.excuse;
    } catch (error) {
        console.error('Error fetching excuse:', error);
        return 'Désolé, une erreur est survenue lors de la récupération de l\'excuse.';
    }
}