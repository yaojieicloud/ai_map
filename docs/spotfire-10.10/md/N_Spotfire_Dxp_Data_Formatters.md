# Spotfire.Dxp.Data.Formatters Namespace

| Spotfire.Dxp.Data.Formatters Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Data.Expressionsnamespace contains classes for formatting values.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [BooleanFormatter](T_Spotfire_Dxp_Data_Formatters_BooleanFormatter.md) | Formatter for boolean values. |
|   | [DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md) | Abstract base class for formatters. Handles read-only state, cloning and formatting of invalid values. |
|   | [DateTimeFormatter](T_Spotfire_Dxp_Data_Formatters_DateTimeFormatter.md) | Formatter for Date, Time, or DateTime values. |
|   | [NumberFormatter](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md) | Abstract base class for number formatters. |
|   | [ShortFormattingSymbol](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md) | Represents a symbol to substitute a power of 10, used when formatting with short number format. |
|   | [ShortFormattingSymbolScheme](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbolScheme.md) | Represents a named list of ShortFormattingSymbol objects, used when formatting with short number format. |
|   | [StringFormatter](T_Spotfire_Dxp_Data_Formatters_StringFormatter.md) | Formatter for string values. |
|   | [TimeSpanFormatter](T_Spotfire_Dxp_Data_Formatters_TimeSpanFormatter.md) | Formatter for TimeSpan values. |

## Interfaces

---

|   | Interface | Description |
| --- | --- | --- |
|   | [IDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md) | Converts an object to and from a string representation. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [DecimalDigitsMode](T_Spotfire_Dxp_Data_Formatters_DecimalDigitsMode.md) | Defines how decimal digits should be handled by a NumberFormatter. |
|   | [NumberFormatCategory](T_Spotfire_Dxp_Data_Formatters_NumberFormatCategory.md) | Defines the different number format categories supported by NumberFormatter. |
|   | [NumberFormatNegativePattern](T_Spotfire_Dxp_Data_Formatters_NumberFormatNegativePattern.md) | Defines how negative values are formatted. |
