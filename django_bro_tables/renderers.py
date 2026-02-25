import csv
from io import StringIO

from rest_framework.renderers import BaseRenderer

#based on django-rest-framework-csv

class BroTSVRenderer(BaseRenderer):
    media_type = 'text/csv'
    format = 'csv'

    def render(self, data, media_type=None, renderer_context=None):
        """
        Renders serialized *data* into CSV. For a dictionary:
        """
        if isinstance(data, dict):
            return data['detail']
        if data is None:
            return ''

        csv_buffer = StringIO()
        csv_writer = csv.writer(csv_buffer, dialect='excel-tab', lineterminator="\n")
        
        if data:
            header = ["#fields"] + list(data[0]._fields)
            data = [header] + data

        for row in data:
            csv_writer.writerow(row)

        return csv_buffer.getvalue().encode('utf-8')
