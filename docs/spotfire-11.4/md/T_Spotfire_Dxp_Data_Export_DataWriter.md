# DataWriter Class

| DataWriter Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents a class capable of exporting data from a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to aStreamgiven a set of ordered row indexes and a enumerable of

            column names.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ExportDataWriter[Spotfire.Dxp.Application.ExtensionCustomDataWriter](T_Spotfire_Dxp_Application_Extension_CustomDataWriter.md)Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)