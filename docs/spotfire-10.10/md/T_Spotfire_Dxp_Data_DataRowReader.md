# DataRowReader Class

| DataRowReader Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a resettable iterator of rows values. It is used to retrieve data from

            a[DataSource](T_Spotfire_Dxp_Data_DataSource.md)or[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataRowReader[Spotfire.Dxp.Application.ExtensionCustomDataRowReader](T_Spotfire_Dxp_Application_Extension_CustomDataRowReader.md)Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class DataRowReader : IDisposable
```

The DataRowReader type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Columns](P_Spotfire_Dxp_Data_DataRowReader_Columns.md) | Represents a collection of the columns that the reader returns. |
|   | [IsClosed](P_Spotfire_Dxp_Data_DataRowReader_IsClosed.md) | Gets a value indicating whether the data reader is closed. |
|   | [ResultProperties](P_Spotfire_Dxp_Data_DataRowReader_ResultProperties.md) | Gets a read-only copy of the result properties, this is properties for the entire reader result and not for a specific column. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Close](M_Spotfire_Dxp_Data_DataRowReader_Close.md) | Closes the data reader. |
|   | [CreateReader(IDataReader)](M_Spotfire_Dxp_Data_DataRowReader_CreateReader.md) | Creates a DataRowReader from the given IDataReader. |
|   | [CreateReader(IDataReader, ResultProperties)](M_Spotfire_Dxp_Data_DataRowReader_CreateReader_1.md) | Creates a DataRowReader from the given IDataReader. |
|   | [CreateReader(IDataReader, IListDataColumnProperties)](M_Spotfire_Dxp_Data_DataRowReader_CreateReader_2.md) | Creates a DataRowReader from the given IDataReader. |
|   | [CreateReader(IDataReader, IListDataColumnProperties, ResultProperties)](M_Spotfire_Dxp_Data_DataRowReader_CreateReader_3.md) | Creates a DataRowReader from the given IDataReader. |
|   | [Dispose](M_Spotfire_Dxp_Data_DataRowReader_Dispose.md) | Dispose method. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Data_DataRowReader_Dispose_1.md) | Call when the caller is finished using the data reader. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [Finalize](M_Spotfire_Dxp_Data_DataRowReader_Finalize.md) | Releases unmanaged resources and performs other cleanup operations before the DataReader2 is reclaimed by garbage collection.(OverridesObjectFinalize.) |
|   | [GetColumnsCore](M_Spotfire_Dxp_Data_DataRowReader_GetColumnsCore.md) | The implementor should provide a list of DataRowReaderColumns that it returns. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetResultPropertiesCore](M_Spotfire_Dxp_Data_DataRowReader_GetResultPropertiesCore.md) | The implementor should provide the result properties. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [MoveNext](M_Spotfire_Dxp_Data_DataRowReader_MoveNext.md) | Advances the reader to the next row. |
|   | [MoveNextCore](M_Spotfire_Dxp_Data_DataRowReader_MoveNextCore.md) | Advance to the next row. The implementor should update all DataValueCursors in the DataRowReaderColumns with values for the next row. |
|   | [Reset](M_Spotfire_Dxp_Data_DataRowReader_Reset.md) | Resets the reader so that the next time MoveNext is called the first row will be returned. |
|   | [ResetCore](M_Spotfire_Dxp_Data_DataRowReader_ResetCore.md) | The implementor should implement this method to reset the enumerator. If this method is called then the MoveNextCore method should return the first row again when called the next time. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Instances of this class can be retrieved from a[DataSourceConnection](T_Spotfire_Dxp_Data_DataSourceConnection.md)or 

            a[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md).
It is not possible to inherit directly from this class, this should be done through the CustomDataRowReader class.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)