# DataReader Class

| DataReader Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Provides reading of a forward-only stream of data rows.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataReaderNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use the Spotfire.Dxp.Data.DataRowReader instead.")] public abstract class DataReader : IDisposable
```

The DataReader type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataReader](M_Spotfire_Dxp_Data_DataReader__ctor.md) | Initializes a new instance of the DataReader class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnCount](P_Spotfire_Dxp_Data_DataReader_ColumnCount.md) | Gets the column count. |
|   | [IsClosed](P_Spotfire_Dxp_Data_DataReader_IsClosed.md) | Gets a value indicating whether the data reader is closed. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Close](M_Spotfire_Dxp_Data_DataReader_Close.md) | Closes the data reader. |
|   | [CreateReader(IDataReader)](M_Spotfire_Dxp_Data_DataReader_CreateReader.md) | Creates a DataReader from the given IDataReader. |
|   | [CreateReader(IDataReader, IListDataColumnProperties)](M_Spotfire_Dxp_Data_DataReader_CreateReader_1.md) | Creates a DataReader from the given IDataReader. |
|   | [Dispose](M_Spotfire_Dxp_Data_DataReader_Dispose.md) | Call when the caller is finished using the data reader. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [Finalize](M_Spotfire_Dxp_Data_DataReader_Finalize.md) | Releases unmanaged resources and performs other cleanup operations before the DataReader is reclaimed by garbage collection.(OverridesObjectFinalize.) |
|   | [GetColumnProperties](M_Spotfire_Dxp_Data_DataReader_GetColumnProperties.md) | Gets the properties for the specified column. |
|   | [GetDataType](M_Spotfire_Dxp_Data_DataReader_GetDataType.md) | Gets the data type of specified column. |
|   | [GetDateTime](M_Spotfire_Dxp_Data_DataReader_GetDateTime.md) | Gets the date and time value of the specified column. |
|   | [GetDecimal](M_Spotfire_Dxp_Data_DataReader_GetDecimal.md) | Gets the fixed-position numeric value of the specified column. |
|   | [GetDouble](M_Spotfire_Dxp_Data_DataReader_GetDouble.md) | Gets the double-precision floating point number of the specified column. |
|   | [GetError](M_Spotfire_Dxp_Data_DataReader_GetError.md) | Gets the error string of an invalid value in the specified column. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetInt](M_Spotfire_Dxp_Data_DataReader_GetInt.md) | Gets the 32-bit signed integer value of the specified column. |
|   | [GetName](M_Spotfire_Dxp_Data_DataReader_GetName.md) | Gets the name of the specified column. |
|   | [GetOrdinal](M_Spotfire_Dxp_Data_DataReader_GetOrdinal.md) | Return the index of the named column. |
|   | [GetString](M_Spotfire_Dxp_Data_DataReader_GetString.md) | Gets the string value of the specified column. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsInvalid](M_Spotfire_Dxp_Data_DataReader_IsInvalid.md) | Return whether value in the specified column is invalid or set to null. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Read](M_Spotfire_Dxp_Data_DataReader_Read.md) | Advances the DataReader to the next row. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IDisposableDispose](M_Spotfire_Dxp_Data_DataReader_System_IDisposable_Dispose.md) | Dispose method. |
Top
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)