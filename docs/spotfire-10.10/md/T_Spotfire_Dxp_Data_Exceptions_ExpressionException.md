# ExpressionException Class

| ExpressionException Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Thrown when there is an error in an expression. See the[ExpressionParseException](T_Spotfire_Dxp_Data_Exceptions_ExpressionParseException.md)and[ExpressionTypeException](T_Spotfire_Dxp_Data_Exceptions_ExpressionTypeException.md)for more specific exceptions which inherit from this class.
## Inheritance Hierarchy

---
SystemObjectSystemException[Spotfire.Dxp.Data.ExceptionsDataException](T_Spotfire_Dxp_Data_Exceptions_DataException.md)Spotfire.Dxp.Data.ExceptionsExpressionException[Spotfire.Dxp.Data.ExceptionsExpressionParseException](T_Spotfire_Dxp_Data_Exceptions_ExpressionParseException.md)[Spotfire.Dxp.Data.ExceptionsExpressionTypeException](T_Spotfire_Dxp_Data_Exceptions_ExpressionTypeException.md)Namespace:[Spotfire.Dxp.Data.Exceptions](N_Spotfire_Dxp_Data_Exceptions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] public class ExpressionException : DataException, ISerializable
```

The ExpressionException type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ExpressionException](M_Spotfire_Dxp_Data_Exceptions_ExpressionException__ctor.md) | Initializes a new instance of the ExpressionException class. Implements ISerializable. |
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
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetBaseException | When overridden in a derived class, returns the Exception that is the root cause of one or more subsequent exceptions.(Inherited fromException.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Exceptions_ExpressionException_GetObjectData.md) | Implements ISerializable.(Overrides[DataExceptionGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_Exceptions_DataException_GetObjectData.md).) |
|   | GetType | Gets the runtime type of the current instance.(Inherited fromException.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Creates and returns a string representation of the current exception.(Inherited fromException.) |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | SerializeObjectState | Occurs when an exception is serialized to create an exception state object that contains serialized data about the exception.(Inherited fromException.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Exceptions Namespace](N_Spotfire_Dxp_Data_Exceptions.md)