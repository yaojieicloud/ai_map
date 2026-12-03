# StringFormatter Class

| StringFormatter Class | Spotfire 15.1 API Reference |
| --- | --- |
Formatter forstringvalues.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.FormattersDataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)Spotfire.Dxp.Data.FormattersStringFormatterNamespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public class StringFormatter : DataFormatterBase
```

The StringFormatter type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [StringFormatter](M_Spotfire_Dxp_Data_Formatters_StringFormatter__ctor.md) | Initializes a new instance of the StringFormatter class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CultureInfo](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureInfo.md) | Gets or sets a CultureInfo object that defines the default formatting.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [CultureName](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureName.md) | Gets or sets the name of the culture that defines the default formatting.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [EmptyString](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_EmptyString.md) | Gets or sets the string used to indicate empty values. (FormatInvalid(String)).(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [ExactParse](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_ExactParse.md) | Gets or sets a value indicating whether the format of the string representation must match the specified format exactly or not. Default is false.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [IsLocalized](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_IsLocalized.md) | Gets a value indicating whether this formatter is localized and always uses CultureInfo derived from the current running thread or not.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [IsReadOnly](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_IsReadOnly.md) | Gets a value indicating whether the formatter is read-only or not.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [Truncate](P_Spotfire_Dxp_Data_Formatters_StringFormatter_Truncate.md) | Gets or sets a value indicating whether the formatted string is truncated or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CheckReadOnly](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CheckReadOnly.md) | Throws InvalidOperationException if the formatter is read-only. Do this check before setting a property.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [Clone](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Clone.md) | Returns a writable copy of this formatter.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [Equals](M_Spotfire_Dxp_Data_Formatters_StringFormatter_Equals.md) | Determines whether the specified Object is equal to the current Object.(Overrides[DataFormatterBaseEquals(Object)](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Equals.md).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [Format](M_Spotfire_Dxp_Data_Formatters_StringFormatter_Format.md) | Converts an object to a string value; no actual conversion is performed. By default the string is truncated to 65535 characters (Truncate).(Overrides[DataFormatterBaseFormat(Object)](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Format.md).) |
|   | [FormatInvalid](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_FormatInvalid.md) | Formats an invalid value. If error is not null, the return value includes the "(error)" string, otherwise EmptyString is returned.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_Formatters_StringFormatter_GetHashCode.md) | Gets a hash code for the current Object.(Overrides[DataFormatterBaseGetHashCode](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_GetHashCode.md).) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Formatters_StringFormatter_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Overrides[DataFormatterBaseGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_GetObjectData.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Parse](M_Spotfire_Dxp_Data_Formatters_StringFormatter_Parse.md) | Returns the string value; no actual conversion is performed.(Overrides[DataFormatterBaseParse(String)](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Parse.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryParse](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_TryParse.md) | Converts a string representation to an object. A return value indicates whether the conversion succeeded or failed.(Inherited from[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)