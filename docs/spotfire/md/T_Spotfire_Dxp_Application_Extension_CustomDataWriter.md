# CustomDataWriter Class

| CustomDataWriter Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for custom data writers. Extend this class to 

            implement a custom data writer.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ExportDataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md)Spotfire.Dxp.Application.ExtensionCustomDataWriterNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomDataWriter : DataWriter
```

The CustomDataWriter type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomDataWriter](M_Spotfire_Dxp_Application_Extension_CustomDataWriter__ctor.md) | Initializes a new instance of the CustomDataWriter class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanWriteFromReader](P_Spotfire_Dxp_Data_Export_DataWriter_CanWriteFromReader.md) | Gets a value indicating whether this instance can write from reader.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanWriteFromReaderCore](M_Spotfire_Dxp_Data_Export_DataWriter_CanWriteFromReaderCore.md) | Gets a value indicating whether Write(Stream, DataRowReader, DataRowReaderColumnCollection) method has been overridden.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Write(Stream, DataRowReader)](M_Spotfire_Dxp_Data_Export_DataWriter_Write.md) | Writes data from DataRowReader to the specified stream.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | [Write(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_1.md) | Writes data from DataRowReader to the specified stream.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | [Write(Stream, DataTable, IEnumerableInt32, IEnumerableString)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_2.md) | Writes data from a DataTable to the specified stream.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | [WriteCore(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_WriteCore.md) | Writes data from DataRowReader to the specified stream. Note that the CanWriteFromReader method must be overridden as well to indicate for API users if the DataWriter has implemented this method.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | [WriteCore(Stream, DataTable, IEnumerableInt32, IEnumerableString)](M_Spotfire_Dxp_Data_Export_DataWriter_WriteCore_1.md) | Writes data from a DataTable to the specified stream.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)