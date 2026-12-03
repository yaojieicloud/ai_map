# DataWriter Class

| DataWriter Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a class capable of exporting data from a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to aStreamgiven a set of ordered row indexes and a enumerable of

            column names.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ExportDataWriter[Spotfire.Dxp.Application.ExtensionCustomDataWriter](T_Spotfire_Dxp_Application_Extension_CustomDataWriter.md)Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class DataWriter
```

The DataWriter type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataWriter](M_Spotfire_Dxp_Data_Export_DataWriter__ctor.md) | Initializes a new instance of the DataWriter class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanWriteFromReader](P_Spotfire_Dxp_Data_Export_DataWriter_CanWriteFromReader.md) | Gets a value indicating whether this instance can write from reader. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanWriteFromReaderCore](M_Spotfire_Dxp_Data_Export_DataWriter_CanWriteFromReaderCore.md) | Gets a value indicating whether Write(Stream, DataRowReader, DataRowReaderColumnCollection) method has been overridden. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Write(Stream, DataRowReader)](M_Spotfire_Dxp_Data_Export_DataWriter_Write.md) | Writes data from DataRowReader to the specified stream. |
|   | [Write(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_1.md) | Writes data from DataRowReader to the specified stream. |
|   | [Write(Stream, DataTable, IEnumerableInt32, IEnumerableString)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_2.md) | Writes data from a DataTable to the specified stream. |
|   | [WriteCore(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_WriteCore.md) | Writes data from DataRowReader to the specified stream. Note that the CanWriteFromReader method must be overridden as well to indicate for API users if the DataWriter has implemented this method. |
|   | [WriteCore(Stream, DataTable, IEnumerableInt32, IEnumerableString)](M_Spotfire_Dxp_Data_Export_DataWriter_WriteCore_1.md) | Writes data from a DataTable to the specified stream. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)