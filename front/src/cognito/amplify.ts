import { Auth } from 'aws-amplify'

class Amplify {
    async showUserData() {
        const user = await Auth.currentAuthenticatedUser()
        console.log(user)
    }
}

export default new Amplify();
