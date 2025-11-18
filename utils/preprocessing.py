import  pandas as pd


#NSL_KDD has 41 features = 1 attack label + 1 difficulty score 
COLUMN_NAMES = [
    'duration','protocol_type','service','flag','src_bytes','dst_bytes','land','wrong_fragment',
    'urgent','hot','num_failed_logins','logged_in','num_compromised','root_shell','su_attempted',
    'num_root','num_file_creations','num_shells','num_access_files','num_outbound_cmds',
    'is_host_login','is_guest_login','count','srv_count','serror_rate','srv_serror_rate',
    'rerror_rate','srv_rerror_rate','same_srv_rate','diff_srv_rate','srv_diff_host_rate',
    'dst_host_count','dst_host_srv_count','dst_host_same_srv_rate','dst_host_diff_srv_rate',
    'dst_host_same_src_port_rate','dst_host_srv_diff_host_rate','dst_host_serror_rate',
    'dst_host_srv_serror_rate','dst_host_rerror_rate','dst_host_srv_rerror_rate',
    'attack','difficulty'
]

def load_nsl_kdd(path):
    df = pd.read_csv(path, names=COLUMN_NAMES)
    return df

def clean_dataset(df):
    #Convert Categorical Columns
    cat_cols = ['protocal_type', 'service', 'flag', 'attack']
    for col in cat_cols:
        df[col] = df[col].astype('category')

    #Create simple attcak categories (Normal vs Attack)
    df['attack_category'] = df['attack'].apply(lambda x: 'normal' if x== 'normal' else 'attack')
    return df