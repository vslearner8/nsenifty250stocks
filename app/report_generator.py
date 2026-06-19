from app.config import REPORT_DIR
 
 
class ReportGenerator:
 
    @staticmethod
    def generate(df):
 
        output_file = (REPORT_DIR /"final_screener.xlsx" )
 
        df.to_excel( 
            output_file, 
        index=False
        )
 
        print( f"Excel generated: {output_file}"  )