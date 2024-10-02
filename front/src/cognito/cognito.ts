import * as CognitoIdentity from 'amazon-cognito-identity-js'
import Config from '../config'

class Cognito {

	private poolData = {
        UserPoolId: Config.UserPoolId,
        ClientId: Config.ClientId,
    }

	private userPool = new CognitoIdentity.CognitoUserPool(this.poolData)

    private attributeList = []

    private dataEmail = {
        Name: 'email',
        Value: 'email@mydomain.com',
    } 
    
	getUserPool() {
        return new CognitoIdentity.CognitoUserPool(this.poolData)
    }
      
    getSession(): string {
        const cognitoUser = this.getUserPool().getCurrentUser()
  
        if (cognitoUser) {
            cognitoUser.getSession((err, session: { isValid: () => any }) => {
                if (err) {
                    console.error('セッションの取得に失敗', err)
                    return 'セッションの取得に失敗'
                }
                
                if (session.isValid()) {
                    console.log('セッションは有効です', session)
                    return 'セッションは有効です'
                } else {
                    console.log('セッションは無効です')
                    return 'セッションは無効です'
                }
            })
        } else {
            console.log('ユーザーがログインしていません')
            return 'ユーザーがログインしていません'
        }
    }

    getUserName(): string {
        return this.getUserPool().getCurrentUser().username ?? 'guest'
    }
}

export default new Cognito()
  