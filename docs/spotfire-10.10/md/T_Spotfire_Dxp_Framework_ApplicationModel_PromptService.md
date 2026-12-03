# PromptService Class

| PromptService Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Allows the user to be prompted for input to various operations.
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessibleDedicatedThreadServiceSpotfire.Dxp.Framework.ApplicationModelPromptServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class PromptService : DedicatedThreadService
```

The PromptService type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IsPromptingAllowed](P_Spotfire_Dxp_Framework_ApplicationModel_PromptService_IsPromptingAllowed.md) | Gets whether or not prompting is allowed in the running application instance. If this method returns false, calls to Prompt(Object, Type) will fail by throwing an InvalidOperationException. |
|   | [PromptMode](P_Spotfire_Dxp_Framework_ApplicationModel_PromptService_PromptMode.md) | Gets the mode in which this service currently operates. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Prompt](M_Spotfire_Dxp_Framework_ApplicationModel_PromptService_Prompt.md) | Prompts the user for input by showing a modal dialog operating on the specified promptModel. A view of type Form must previously have been registered for the type of the specified promptModel by overriding RegisterViews(AddInViewRegistrar). |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
This service is 

            always available in the application but the calls toPrompt(Object, Type)will throw exceptions if the application is running in a mode in which

            it is not possible to interact with the user (for example headless mode).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)