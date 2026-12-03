# NumberFormatter Class

| NumberFormatter Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Abstract base class for number formatters.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.FormattersDataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)Spotfire.Dxp.Data.FormattersNumberFormatterNamespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public abstract class NumberFormatter : DataFormatterBase
```

The NumberFormatter type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [NumberFormatter](M_Spotfire_Dxp_Data_Formatters_NumberFormatter__ctor.md) | Initializes a new instance of the NumberFormatter class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Category](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_Category.md) | Gets or sets the NumberFormatCategory. |
|   | [CultureInfo](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_CultureInfo.md) | Gets or sets a CultureInfo object that defines the default formatting.(Overrides[DataFormatterBaseCultureInfo](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureInfo.md).) |
|   | [CurrencyCulture](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_CurrencyCulture.md) | Gets or sets a culture that defines the currency formatting. The following properties are used: CurrencySymbol and CurrencyPositivePattern. |
|   | [DecimalDigits](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_DecimalDigits.md) | Gets or sets the number of decimal digits. If not explicitly set, a default value is returned according to the current Category: General: -1 (not applicable)Number: CultureInfo.NumberFormat.NumberDecimalDigitsCurrency: CultureInfo.NumberFormat.CurrencyDecimalDigitsPercentage: CultureInfo.NumberFormat.PercentDecimalDigitsScientific: 6 Custom: -1 (not applicable) |
|   | [DecimalDigitsMode](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_DecimalDigitsMode.md) | Gets or sets a value indicating how decimal digits should be handled. DecimalDigitsMode. |
|   | [EmptyString](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_EmptyString.md) | Gets or sets the string used to indicate empty values. (FormatInvalid(String)).(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [ExactParse](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_ExactParse.md) | Gets or sets a value indicating whether the format of the string representation must match the specified format exactly or not. Default is false.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [FormatInfo](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_FormatInfo.md) | Gets the number formatting according to the current configuration of the DecimalDigits, GroupSeparatorEnabled, NegativePattern and CurrencyCulture properties. |
|   | [FormatString](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_FormatString.md) | Gets or sets a format string that defines how values are formatted. |
|   | [GroupSeparatorEnabled](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_GroupSeparatorEnabled.md) | Gets or sets a value indicating whether the group separator is enabled or not. |
|   | [IsLocalized](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_IsLocalized.md) | Gets a value indicating whether this formatter is localized and always uses CultureInfo derived from the current running thread or not.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [IsReadOnly](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_IsReadOnly.md) | Gets a value indicating whether the formatter is read-only or not.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [NegativePattern](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_NegativePattern.md) | Gets or sets the NumberFormatNegativePattern. |
|   | [NumberStyles](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_NumberStyles.md) | Gets or sets a NumberStyles object that defines how string representations are parsed. |
|   | [ShortFormattingEnabled](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_ShortFormattingEnabled.md) | Gets or sets a value indicating whether or not short number formatting should be used. |
|   | [ShortFormattingSymbolScheme](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_ShortFormattingSymbolScheme.md) | Gets or sets the symbol scheme to use for short number formatting. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CheckReadOnly](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CheckReadOnly.md) | Throws InvalidOperationException if the formatter is read-only. Do this check before setting a property.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [Clone](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Clone.md) | Returns a writable copy of this formatter.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [Equals](M_Spotfire_Dxp_Data_Formatters_NumberFormatter_Equals.md) | Determines whether the specified Object is equal to the current Object.(Overrides[DataFormatterBaseEquals(Object)](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Equals.md).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [Format](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Format.md) | Override this method to convert an object to a string value.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [FormatInvalid](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_FormatInvalid.md) | Formats an invalid value. If error is not null, the return value includes the "(error)" string, otherwise EmptyString is returned.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_Formatters_NumberFormatter_GetHashCode.md) | Gets a hash code for the current Object.(Overrides[DataFormatterBaseGetHashCode](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_GetHashCode.md).) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Formatters_NumberFormatter_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Overrides[DataFormatterBaseGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_GetObjectData.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Parse](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Parse.md) | Override this method to convert a string value to an object.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryParse](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_TryParse.md) | Converts a string representation to an object. A return value indicates whether the conversion succeeded or failed.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)