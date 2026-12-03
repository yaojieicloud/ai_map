# ActionAiTool Class

| ActionAiTool Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an AI tool that can be passed to chat completion to allow the model to invoke

            callbacks with structured arguments.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.AiAiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md)Spotfire.Dxp.Framework.AiActionAiToolNamespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ActionAiTool : AiTool
```

The ActionAiTool type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ActionAiTool](M_Spotfire_Dxp_Framework_Ai_ActionAiTool__ctor.md) | Initializes a new instance of the ActionAiTool class. This overload accepts a dynamic callback object, which allows ClearScript to marshal a JavaScript function directly without requiring an explicit delegate conversion. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Name](P_Spotfire_Dxp_Framework_Ai_AiTool_Name.md) | Gets the tool name.(Inherited from[AiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)