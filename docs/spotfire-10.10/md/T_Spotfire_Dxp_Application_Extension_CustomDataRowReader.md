# CustomDataRowReader Class

| CustomDataRowReader Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for custom data readers. Extend this class to implement a custom

             data reader. This can be used in for example a[CustomDataSource](T_Spotfire_Dxp_Application_Extension_CustomDataSource.md)or a[CustomDataTransformation](T_Spotfire_Dxp_Application_Extension_CustomDataTransformation.md)
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)Spotfire.Dxp.Application.ExtensionCustomDataRowReaderNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class CustomDataRowReader : DataRowReader
```

The CustomDataRowReader type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomDataRowReader](M_Spotfire_Dxp_Application_Extension_CustomDataRowReader__ctor.md) | Initializes a new instance of the CustomDataRowReader class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Columns](P_Spotfire_Dxp_Data_DataRowReader_Columns.md) | Represents a collection of the columns that the reader returns.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | [IsClosed](P_Spotfire_Dxp_Data_DataRowReader_IsClosed.md) | Gets a value indicating whether the data reader is closed.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | [ResultProperties](P_Spotfire_Dxp_Data_DataRowReader_ResultProperties.md) | Gets a read-only copy of the result properties, this is properties for the entire reader result and not for a specific column.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Close](M_Spotfire_Dxp_Data_DataRowReader_Close.md) | Closes the data reader.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | [Dispose](M_Spotfire_Dxp_Data_DataRowReader_Dispose.md) | Dispose method.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Data_DataRowReader_Dispose_1.md) | Call when the caller is finished using the data reader.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [Finalize](M_Spotfire_Dxp_Data_DataRowReader_Finalize.md) | Releases unmanaged resources and performs other cleanup operations before the DataReader2 is reclaimed by garbage collection.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | [GetColumnsCore](M_Spotfire_Dxp_Data_DataRowReader_GetColumnsCore.md) | The implementor should provide a list of DataRowReaderColumns that it returns.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetResultPropertiesCore](M_Spotfire_Dxp_Data_DataRowReader_GetResultPropertiesCore.md) | The implementor should provide the result properties.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [MoveNext](M_Spotfire_Dxp_Data_DataRowReader_MoveNext.md) | Advances the reader to the next row.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | [MoveNextCore](M_Spotfire_Dxp_Data_DataRowReader_MoveNextCore.md) | Advance to the next row. The implementor should update all DataValueCursors in the DataRowReaderColumns with values for the next row.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | [Reset](M_Spotfire_Dxp_Data_DataRowReader_Reset.md) | Resets the reader so that the next time MoveNext is called the first row will be returned.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | [ResetCore](M_Spotfire_Dxp_Data_DataRowReader_ResetCore.md) | The implementor should implement this method to reset the enumerator. If this method is called then the MoveNextCore method should return the first row again when called the next time.(Inherited from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Examples

---
C#
```csharp
public class EveryNColumnsTransformationReader : CustomDataRowReader { private DataRowReader inputReader; private List<DataRowReaderColumn> columns; public EveryNColumnsTransformationReader(DataRowReader inputReader, int n) { this.inputReader = inputReader; this.columns = new List<DataRowReaderColumn>(); int i = 0; foreach (DataRowReaderColumn col in inputReader.Columns) { if (i % n == 0) { this.columns.Add( new DataRowReaderColumn( col.Name, col.DataType, col.Properties, col.Cursor)); } i++; } } protected override IEnumerable<DataRowReaderColumn> GetColumnsCore() { return this.columns; } protected override ResultProperties GetResultPropertiesCore() { return this.inputReader.ResultProperties; } protected override void ResetCore() { this.inputReader.Reset(); } protected override bool MoveNextCore() { this.inputReader.MoveNext(); } }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)