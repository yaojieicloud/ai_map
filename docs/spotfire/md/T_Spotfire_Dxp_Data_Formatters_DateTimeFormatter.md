# DateTimeFormatter Class

| DateTimeFormatter Class | Spotfire 15.1 API Reference |
| --- | --- |
Formatter for[Date](F_Spotfire_Dxp_Data_DataType_Date.md),[Time](F_Spotfire_Dxp_Data_DataType_Time.md),

            or[DateTime](F_Spotfire_Dxp_Data_DataType_DateTime.md)values.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.FormattersDataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)Spotfire.Dxp.Data.FormattersDateTimeFormatterNamespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class DateTimeFormatter : DataFormatterBase
```

The DateTimeFormatter type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CultureInfo](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureInfo.md) | Gets or sets a CultureInfo object that defines the default formatting.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [CultureName](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureName.md) | Gets or sets the name of the culture that defines the default formatting.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [DateTimeStyles](P_Spotfire_Dxp_Data_Formatters_DateTimeFormatter_DateTimeStyles.md) | Gets or sets a DateTimeStyles object that defines how string representations are parsed. |
|   | [EmptyString](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_EmptyString.md) | Gets or sets the string used to indicate empty values. (FormatInvalid(String)).(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [ExactParse](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_ExactParse.md) | Gets or sets a value indicating whether the format of the string representation must match the specified format exactly or not. Default is false.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [FormatString](P_Spotfire_Dxp_Data_Formatters_DateTimeFormatter_FormatString.md) | Gets or sets a format string that defines how values are formatted. |
|   | [IsLocalized](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_IsLocalized.md) | Gets a value indicating whether this formatter is localized and always uses CultureInfo derived from the current running thread or not.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [IsReadOnly](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_IsReadOnly.md) | Gets a value indicating whether the formatter is read-only or not.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clone](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Clone.md) | Returns a writable copy of this formatter.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [FormatInvalid](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_FormatInvalid.md) | Formats an invalid value. If error is not null, the return value includes the "(error)" string, otherwise EmptyString is returned.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Formatters_DateTimeFormatter_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Overrides[DataFormatterBaseGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_GetObjectData.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)