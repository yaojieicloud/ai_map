# DataType Class

| DataType Class | Spotfire 15.1 API Reference |
| --- | --- |
This class contains information about a Spotfire data type and the properties of that data type.

            This is an enumeration class with one static instance for each of the supported data types.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataTypeNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] [ImmutableAttribute] public sealed class DataType : IObjectReference
```

The DataType type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoIndexUniqueValueCount](P_Spotfire_Dxp_Data_DataType_AutoIndexUniqueValueCount.md) | Gets the unique value count threshold value for auto-indexing. An imported column with a unique value count less or equal to this threshold will always be indexed. |
|   | [AvailableDataTypes](P_Spotfire_Dxp_Data_DataType_AvailableDataTypes.md) | Gets the available data types. |
|   | [DefaultComparer](P_Spotfire_Dxp_Data_DataType_DefaultComparer.md) | Gets the default comparer for this DataType. |
|   | [DefaultValue](P_Spotfire_Dxp_Data_DataType_DefaultValue.md) | Gets the default value for the underlying type. |
|   | [Formatter](P_Spotfire_Dxp_Data_DataType_Formatter.md) | Gets a default, user localized, read-only formatter for this data type. |
|   | [InvariantFormatter](P_Spotfire_Dxp_Data_DataType_InvariantFormatter.md) | Gets a read-only formatter for this data type that does invariant formatting. This formatting is independent of localization and uses InvariantCulture. |
|   | [IsNumeric](P_Spotfire_Dxp_Data_DataType_IsNumeric.md) | Gets a value indicating whether the data type is numeric or not, that is, Integer, Currency, Real, LongInteger or SingleReal |
|   | [IsSimple](P_Spotfire_Dxp_Data_DataType_IsSimple.md) | Gets a value indicating whether the data type is considered simple or not. E.g. String and int (etc) are simple, Binary is not. |
|   | [IsTime](P_Spotfire_Dxp_Data_DataType_IsTime.md) | Gets a value indicating whether the data type represents time or not, that is, Date, Time or DateTime. |
|   | [Name](P_Spotfire_Dxp_Data_DataType_Name.md) | Gets the type name. |
|   | [NullValue](P_Spotfire_Dxp_Data_DataType_NullValue.md) | Gets a null (empty) value for the underlying type. |
|   | [RepresentationType](P_Spotfire_Dxp_Data_DataType_RepresentationType.md) | Gets the representation type of the data type. This is the .NET type that values of this data type are stored as. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCultureSpecificFormatter(CultureInfo)](M_Spotfire_Dxp_Data_DataType_CreateCultureSpecificFormatter.md) | Obsolete.Creates a culture specific formatter for this data type. A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter. |
|   | [CreateCultureSpecificFormatter(String)](M_Spotfire_Dxp_Data_DataType_CreateCultureSpecificFormatter_1.md) | Creates a culture specific formatter for this data type. A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter. |
|   | [CreateFormatter](M_Spotfire_Dxp_Data_DataType_CreateFormatter.md) | Obsolete.Creates a user localized formatter for this data type. A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter. |
|   | [CreateFormatter(CultureInfo)](M_Spotfire_Dxp_Data_DataType_CreateFormatter_1.md) | Obsolete.Creates a culture specific formatter for this data type. A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter. |
|   | [CreateList](M_Spotfire_Dxp_Data_DataType_CreateList.md) | Obsolete.Create an array of the representation type. |
|   | [CreateLocalizedFormatter](M_Spotfire_Dxp_Data_DataType_CreateLocalizedFormatter.md) | Creates a user localized formatter for this data type. A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [FromExternalDataType](M_Spotfire_Dxp_Data_DataType_FromExternalDataType.md) | Converts a DataSourceDataType to a DataType. |
|   | [FromImportReaderColumn](M_Spotfire_Dxp_Data_DataType_FromImportReaderColumn.md) | Converts the type of a column, from an IDataReader, to the DataType used in the Data Manager. |
|   | [FromImportType](M_Spotfire_Dxp_Data_DataType_FromImportType.md) | Converts the type from an import source to the DataType used in the Data Manager. |
|   | [FromName](M_Spotfire_Dxp_Data_DataType_FromName.md) | Looks up a data type by name. |
|   | [GetDataType](M_Spotfire_Dxp_Data_DataType_GetDataType.md) | Gets the DataType with the given name. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetRealObject](M_Spotfire_Dxp_Data_DataType_GetRealObject.md) | Returns the real object that should be deserialized, rather than the object that the serialized stream specifies. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Data_DataType_ToString.md) | Get the name of the data type.(OverridesObjectToString.) |
|   | [TryConvertFromNumeric](M_Spotfire_Dxp_Data_DataType_TryConvertFromNumeric.md) | Converts a value from a numeric (double) representation, to the value representation defined by dataType. |
|   | [TryConvertToNumeric](M_Spotfire_Dxp_Data_DataType_TryConvertToNumeric.md) | Converts a value to a numeric (double) representation. |
|   | [Validate](M_Spotfire_Dxp_Data_DataType_Validate.md) | Validates a value with the representation type. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Binary](F_Spotfire_Dxp_Data_DataType_Binary.md) | Binary type. |
|   | [Boolean](F_Spotfire_Dxp_Data_DataType_Boolean.md) | Boolean type. |
|   | [Currency](F_Spotfire_Dxp_Data_DataType_Currency.md) | Currency type. |
|   | [Date](F_Spotfire_Dxp_Data_DataType_Date.md) | Date type. |
|   | [DateTime](F_Spotfire_Dxp_Data_DataType_DateTime.md) | DateTime type (both date and a time stamp). |
|   | [Integer](F_Spotfire_Dxp_Data_DataType_Integer.md) | Integer type. |
|   | [LongInteger](F_Spotfire_Dxp_Data_DataType_LongInteger.md) | Long integer type. |
|   | [Real](F_Spotfire_Dxp_Data_DataType_Real.md) | Real (double) type. |
|   | [SingleReal](F_Spotfire_Dxp_Data_DataType_SingleReal.md) | Short Real (float) type. |
|   | [String](F_Spotfire_Dxp_Data_DataType_String.md) | String type. |
|   | [Time](F_Spotfire_Dxp_Data_DataType_Time.md) | Timestamp type (not including date). |
|   | [TimeSpan](F_Spotfire_Dxp_Data_DataType_TimeSpan.md) | Time span type. |
|   | [Undefined](F_Spotfire_Dxp_Data_DataType_Undefined.md) | Undefined type. This is not a real data type but can be used in some places when any type is acceptable. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)