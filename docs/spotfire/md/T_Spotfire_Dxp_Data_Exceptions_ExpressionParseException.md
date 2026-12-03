# ExpressionParseException Class

| ExpressionParseException Class | Spotfire 15.1 API Reference |
| --- | --- |
This exception is thrown when an invalid expression fails to parse.
## Inheritance Hierarchy

---
SystemObjectSystemException[Spotfire.Dxp.Data.ExceptionsDataException](T_Spotfire_Dxp_Data_Exceptions_DataException.md)[Spotfire.Dxp.Data.ExceptionsExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md)Spotfire.Dxp.Data.ExceptionsExpressionParseExceptionNamespace:[Spotfire.Dxp.Data.Exceptions](N_Spotfire_Dxp_Data_Exceptions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class ExpressionParseException : ExpressionException
```

The ExpressionParseException type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Column](P_Spotfire_Dxp_Data_Exceptions_ExpressionParseException_Column.md) | Gets the column number where the error occurred. |
|   | Data | Gets a collection of key/value pairs that provide additional user-defined information about the exception.(Inherited fromException.) |
|   | [ExpressionContext](P_Spotfire_Dxp_Data_Exceptions_ExpressionParseException_ExpressionContext.md) | Gets the part of the expression around where the error occurred. |
|   | HelpLink | Gets or sets a link to the help file associated with this exception.(Inherited fromException.) |
|   | HResult | Gets or sets HRESULT, a coded numerical value that is assigned to a specific exception.(Inherited fromException.) |
|   | InnerException | Gets the Exception instance that caused the current exception.(Inherited fromException.) |
|   | [Line](P_Spotfire_Dxp_Data_Exceptions_ExpressionParseException_Line.md) | Gets the line number where the error occurred. |
|   | Message | Gets a message that describes the current exception.(Inherited fromException.) |
|   | Source | Gets or sets the name of the application or the object that causes the error.(Inherited fromException.) |
|   | StackTrace | Gets a string representation of the immediate frames on the call stack.(Inherited fromException.) |
|   | TargetSite | Gets the method that throws the current exception.(Inherited fromException.) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetBaseException | When overridden in a derived class, returns the Exception that is the root cause of one or more subsequent exceptions.(Inherited fromException.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetObjectData | When overridden in a derived class, sets the SerializationInfo with information about the exception.(Inherited fromException.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Exceptions Namespace](N_Spotfire_Dxp_Data_Exceptions.md)