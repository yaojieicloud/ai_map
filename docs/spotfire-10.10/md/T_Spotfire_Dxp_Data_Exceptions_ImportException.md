# ImportException Class

| ImportException Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
An import exception can be thrown when a data source

            cannot read data.
## Inheritance Hierarchy

---
SystemObjectSystemException[Spotfire.Dxp.Data.ExceptionsDataException](T_Spotfire_Dxp_Data_Exceptions_DataException.md)Spotfire.Dxp.Data.ExceptionsImportExceptionNamespace:[Spotfire.Dxp.Data.Exceptions](N_Spotfire_Dxp_Data_Exceptions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] public sealed class ImportException : DataException
```

The ImportException type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ImportException](M_Spotfire_Dxp_Data_Exceptions_ImportException__ctor.md) | Initializes a new instance of the ImportException class. |
|   | [ImportException(String)](M_Spotfire_Dxp_Data_Exceptions_ImportException__ctor_1.md) | Initializes a new instance of the ImportException class. |
|   | [ImportException(String, Exception)](M_Spotfire_Dxp_Data_Exceptions_ImportException__ctor_2.md) | Initializes a new instance of the ImportException class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | Data | Gets a collection of key/value pairs that provide additional user-defined information about the exception.(Inherited fromException.) |
|   | HelpLink | Gets or sets a link to the help file associated with this exception.(Inherited fromException.) |
|   | HResult | Gets or sets HRESULT, a coded numerical value that is assigned to a specific exception.(Inherited fromException.) |
|   | InnerException | Gets the Exception instance that caused the current exception.(Inherited fromException.) |
|   | Message | Gets a message that describes the current exception.(Inherited fromException.) |
|   | Source | Gets or sets the name of the application or the object that causes the error.(Inherited fromException.) |
|   | StackTrace | Gets a string representation of the immediate frames on the call stack.(Inherited fromException.) |
|   | TargetSite | Gets the method that throws the current exception.(Inherited fromException.) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetBaseException | When overridden in a derived class, returns the Exception that is the root cause of one or more subsequent exceptions.(Inherited fromException.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Exceptions_DataException_GetObjectData.md) | Implements ISerializable.(Inherited from[DataException](T_Spotfire_Dxp_Data_Exceptions_DataException.md).) |
|   | GetType | Gets the runtime type of the current instance.(Inherited fromException.) |
|   | ToString | Creates and returns a string representation of the current exception.(Inherited fromException.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Exceptions Namespace](N_Spotfire_Dxp_Data_Exceptions.md)