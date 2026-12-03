# DataFormatterBase Class

| DataFormatterBase Class | Spotfire 15.1 API Reference |
| --- | --- |
Abstract base class for formatters. Handles read-only state, cloning

            and formatting of invalid values.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.FormattersDataFormatterBase[Spotfire.Dxp.Data.FormattersBooleanFormatter](T_Spotfire_Dxp_Data_Formatters_BooleanFormatter.md)[Spotfire.Dxp.Data.FormattersDateTimeFormatter](T_Spotfire_Dxp_Data_Formatters_DateTimeFormatter.md)[Spotfire.Dxp.Data.FormattersNumberFormatter](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md)[Spotfire.Dxp.Data.FormattersStringFormatter](T_Spotfire_Dxp_Data_Formatters_StringFormatter.md)[Spotfire.Dxp.Data.FormattersTimeSpanFormatter](T_Spotfire_Dxp_Data_Formatters_TimeSpanFormatter.md)Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(10, 10)] public abstract class DataFormatterBase : IDataFormatter, ICloneable, ISerializable
```

The DataFormatterBase type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataFormatterBase](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase__ctor.md) | Initializes a new instance of the DataFormatterBase class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CultureInfo](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureInfo.md) | Gets or sets a CultureInfo object that defines the default formatting. |
|   | [CultureName](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureName.md) | Gets or sets the name of the culture that defines the default formatting. |
|   | [EmptyString](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_EmptyString.md) | Gets or sets the string used to indicate empty values. (FormatInvalid(String)). |
|   | [ExactParse](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_ExactParse.md) | Gets or sets a value indicating whether the format of the string representation must match the specified format exactly or not. Default is false. |
|   | [IsLocalized](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_IsLocalized.md) | Gets a value indicating whether this formatter is localized and always uses CultureInfo derived from the current running thread or not. |
|   | [IsReadOnly](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_IsReadOnly.md) | Gets a value indicating whether the formatter is read-only or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AsReadOnly](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_AsReadOnly.md) | Returns the given formatter if already read-only, otherwise a read-only copy. |
|   | [CheckReadOnly](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CheckReadOnly.md) | Throws InvalidOperationException if the formatter is read-only. Do this check before setting a property. |
|   | [Clone](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Clone.md) | Returns a writable copy of this formatter. |
|   | [Equals](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Equals.md) | Determines whether the specified Object is equal to the current Object.(OverridesObjectEquals(Object).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [Format](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Format.md) | Override this method to convert an object to a string value. |
|   | [FormatInvalid](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_FormatInvalid.md) | Formats an invalid value. If error is not null, the return value includes the "(error)" string, otherwise EmptyString is returned. |
|   | [GetHashCode](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_GetHashCode.md) | Gets a hash code for the current Object.(OverridesObjectGetHashCode.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Parse](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_Parse.md) | Override this method to convert a string value to an object. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryParse](M_Spotfire_Dxp_Data_Formatters_DataFormatterBase_TryParse.md) | Converts a string representation to an object. A return value indicates whether the conversion succeeded or failed. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)