# PromptCanceledException Class

| PromptCanceledException Class | Spotfire 15.1 API Reference |
| --- | --- |
The exception that is thrown to indicate that a user has

            canceled a prompt.
## Inheritance Hierarchy

---
SystemObjectSystemException[Spotfire.Dxp.Framework.ApplicationModelCanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md)Spotfire.Dxp.Framework.ApplicationModelPromptCanceledExceptionNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] public sealed class PromptCanceledException : CanceledException
```

The PromptCanceledException type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PromptCanceledException](M_Spotfire_Dxp_Framework_ApplicationModel_PromptCanceledException__ctor.md) | Initializes a new instance of the PromptCanceledException class. |
|   | [PromptCanceledException(String)](M_Spotfire_Dxp_Framework_ApplicationModel_PromptCanceledException__ctor_1.md) | Initializes a new instance of the PromptCanceledException class. |
|   | [PromptCanceledException(String, Exception)](M_Spotfire_Dxp_Framework_ApplicationModel_PromptCanceledException__ctor_2.md) | Initializes a new instance of the PromptCanceledException class with a specified error message and a reference to the inner exception that is the cause of this exception. |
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetBaseException | When overridden in a derived class, returns the Exception that is the root cause of one or more subsequent exceptions.(Inherited fromException.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetObjectData | When overridden in a derived class, sets the SerializationInfo with information about the exception.(Inherited fromException.) |
|   | GetType | Gets the runtime type of the current instance.(Inherited fromException.) |
|   | ToString | Creates and returns a string representation of the current exception.(Inherited fromException.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)