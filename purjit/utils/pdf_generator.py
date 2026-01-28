# utils/pdf_generator.py - WITH ORDER HISTORY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime
import os


class PDFReportGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._create_custom_styles()

    def _create_custom_styles(self):
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#6B3410'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))

        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#8B4513'),
            spaceAfter=12,
            fontName='Helvetica-Bold'
        ))

        self.styles.add(ParagraphStyle(
            name='SectionHeading',
            parent=self.styles['Heading3'],
            fontSize=14,
            textColor=colors.HexColor('#6B3410'),
            spaceAfter=10,
            spaceBefore=15,
            fontName='Helvetica-Bold'
        ))

    def generate_report(self, filename, period, stats_data):
        """Generate complete PDF report with order history"""
        doc = SimpleDocTemplate(filename, pagesize=letter,
                                rightMargin=72, leftMargin=72,
                                topMargin=72, bottomMargin=18)

        elements = []

        # Page 1: Summary and Statistics
        elements.extend(self._create_header(period))
        elements.extend(self._create_summary_section(stats_data))
        elements.extend(self._create_revenue_section(stats_data))
        elements.extend(self._create_best_sellers_section(stats_data))

        # Page 2: Order History (if available)
        if stats_data.get('orders'):
            elements.append(PageBreak())
            elements.extend(self._create_order_history_section(stats_data.get('orders', []), period))

        elements.extend(self._create_footer())

        doc.build(elements, onFirstPage=self._add_page_number,
                  onLaterPages=self._add_page_number)

        return filename

    def _create_header(self, period):
        elements = []

        title = Paragraph("Deal or Noodle", self.styles['CustomTitle'])
        elements.append(title)

        report_title = Paragraph(f"{period} Sales Report", self.styles['CustomSubtitle'])
        elements.append(report_title)

        date_str = datetime.now().strftime("%B %d, %Y at %I:%M %p")
        date_para = Paragraph(f"Generated on: {date_str}", self.styles['Normal'])
        elements.append(date_para)
        elements.append(Spacer(1, 0.3 * inch))

        from reportlab.platypus import HRFlowable
        elements.append(HRFlowable(width="100%", thickness=2,
                                   color=colors.HexColor('#D4B896')))
        elements.append(Spacer(1, 0.2 * inch))

        return elements

    def _create_summary_section(self, stats):
        elements = []

        heading = Paragraph("Summary Statistics", self.styles['SectionHeading'])
        elements.append(heading)
        elements.append(Spacer(1, 0.1 * inch))

        summary_data = [
            ['Metric', 'Value'],
            ['Total Orders', f"{stats.get('total_orders', 0):,}"],
            ['Total Revenue', f"Php {stats.get('total_revenue', 0):,.2f}"],
            ['Average Order Value', f"Php {stats.get('avg_order', 0):,.2f}"],
            ['Best Selling Item', stats.get('top_item', 'N/A')],
            ['Units Sold (Best Seller)', f"{stats.get('top_count', 0):,}"]
        ]

        summary_table = Table(summary_data, colWidths=[3 * inch, 3 * inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8B4513')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#FFF8F0')),
            ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor('#6B3410')),
            ('ALIGN', (0, 1), (0, -1), 'LEFT'),
            ('ALIGN', (1, 1), (1, -1), 'RIGHT'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 11),
            ('TOPPADDING', (0, 1), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#D4B896')),
            ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#8B4513')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1),
             [colors.HexColor('#FFF8F0'), colors.white])
        ]))

        elements.append(summary_table)
        elements.append(Spacer(1, 0.3 * inch))

        return elements

    def _create_revenue_section(self, stats):
        elements = []

        heading = Paragraph("Revenue Trend", self.styles['SectionHeading'])
        elements.append(heading)
        elements.append(Spacer(1, 0.1 * inch))

        revenue_data = stats.get('revenue_data', {'labels': [], 'values': []})

        if revenue_data['labels'] and revenue_data['values']:
            table_data = [['Period', 'Revenue']]

            for label, value in zip(revenue_data['labels'], revenue_data['values']):
                table_data.append([str(label), f"Php {value:,.2f}"])

            revenue_table = Table(table_data, colWidths=[2 * inch, 2 * inch])
            revenue_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8B4513')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor('#6B3410')),
                ('ALIGN', (0, 1), (0, -1), 'CENTER'),
                ('ALIGN', (1, 1), (1, -1), 'RIGHT'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('TOPPADDING', (0, 1), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D4B896')),
                ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#8B4513')),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1),
                 [colors.HexColor('#FFF8F0'), colors.white])
            ]))

            elements.append(revenue_table)
        else:
            elements.append(Paragraph("No revenue data available.", self.styles['Normal']))

        elements.append(Spacer(1, 0.3 * inch))
        return elements

    def _create_best_sellers_section(self, stats):
        elements = []

        heading = Paragraph("Best Selling Items", self.styles['SectionHeading'])
        elements.append(heading)
        elements.append(Spacer(1, 0.1 * inch))

        best_sellers = stats.get('best_sellers_data', {'labels': [], 'values': []})

        if best_sellers['labels'] and best_sellers['values']:
            table_data = [['Rank', 'Item Name', 'Units Sold']]

            for rank, (label, value) in enumerate(zip(best_sellers['labels'],
                                                      best_sellers['values']), 1):
                table_data.append([str(rank), str(label), f"{value:,}"])

            sellers_table = Table(table_data, colWidths=[0.75 * inch, 3.5 * inch, 1.75 * inch])
            sellers_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#A0522D')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor('#6B3410')),
                ('ALIGN', (0, 1), (0, -1), 'CENTER'),
                ('ALIGN', (1, 1), (1, -1), 'LEFT'),
                ('ALIGN', (2, 1), (2, -1), 'RIGHT'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('TOPPADDING', (0, 1), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D4B896')),
                ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#A0522D')),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1),
                 [colors.HexColor('#FFF8F0'), colors.white]),
                ('FONTNAME', (0, 1), (-1, 1), 'Helvetica-Bold'),
                ('TEXTCOLOR', (0, 1), (-1, 1), colors.HexColor('#8B4513'))
            ]))

            elements.append(sellers_table)
        else:
            elements.append(Paragraph("No best seller data available.", self.styles['Normal']))

        elements.append(Spacer(1, 0.3 * inch))
        return elements

    def _create_order_history_section(self, orders, period):
        """NEW: Create order history section"""
        elements = []

        heading = Paragraph(f"Order History ({period})", self.styles['SectionHeading'])
        elements.append(heading)
        elements.append(Spacer(1, 0.1 * inch))

        if not orders:
            elements.append(Paragraph("No orders found for this period.", self.styles['Normal']))
            return elements


        # Limit to 50 orders for PDF
        display_orders = orders[:100000000]

        # Create table with order history
        table_data = [['Order #', 'Date & Time', 'Total']]

        for order in display_orders:
            order_num, items, total, date, _ = order  # Unpack order data

            # Format total with Php
            total_formatted = f"Php {total}" if isinstance(total, str) else f"Php {float(total):,.2f}"

            table_data.append([
                str(order_num),
                str(date),
                total_formatted
            ])

        # Create table
        orders_table = Table(table_data, colWidths=[1.2 * inch, 2.5 * inch, 1.5 * inch])
        orders_table.setStyle(TableStyle([
            # Header
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8B4513')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),

            # Body
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor('#6B3410')),
            ('ALIGN', (0, 1), (0, -1), 'CENTER'),  # Order # centered
            ('ALIGN', (1, 1), (1, -1), 'LEFT'),  # Date left
            ('ALIGN', (2, 1), (2, -1), 'RIGHT'),  # Total right
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('TOPPADDING', (0, 1), (-1, -1), 5),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 5),

            # Grid
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D4B896')),
            ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#8B4513')),

            # Alternate rows
            ('ROWBACKGROUNDS', (0, 1), (-1, -1),
             [colors.HexColor('#FFF8F0'), colors.white])
        ]))

        elements.append(orders_table)
        elements.append(Spacer(1, 0.2 * inch))

        return elements

    def _create_footer(self):
        elements = []

        elements.append(Spacer(1, 0.5 * inch))

        from reportlab.platypus import HRFlowable
        elements.append(HRFlowable(width="100%", thickness=2,
                                   color=colors.HexColor('#D4B896')))
        elements.append(Spacer(1, 0.1 * inch))

        footer_text = Paragraph(
            "This report is confidential and intended for internal use only.<br/>"
            "© 2025 Deal or Noodle. All rights reserved.",
            self.styles['Normal']
        )
        elements.append(footer_text)

        return elements

    def _add_page_number(self, canvas, doc):
        page_num = canvas.getPageNumber()
        text = f"Page {page_num}"
        canvas.saveState()
        canvas.setFont('Helvetica', 9)
        canvas.setFillColor(colors.HexColor('#8B4513'))
        canvas.drawRightString(7.5 * inch, 0.5 * inch, text)
        canvas.restoreState()