# AiServiceGetModel Method

| AiServiceGetModel Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the first configured model tagged with all of the given tags (compared case-insensitively),

            in configured order, ornullwhen no model matches.Namespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public virtual AiModel GetModel( string tag, params string[] additionalTags )
```

##### Parameters
tagType:SystemStringA required tag; at least one tag must be supplied. See[AiModelTag](T_Spotfire_Dxp_Framework_Ai_AiModelTag.md)for the well-known tags.additionalTagsType:SystemStringFurther tags that a matching model must also carry.
##### Return Value
Type:[AiModel](T_Spotfire_Dxp_Framework_Ai_AiModel.md)The first model carrying every given tag, ornullwhen none match.
## Remarks

---
This forms a First/FirstOrDefault pair with[GetDefaultModel](M_Spotfire_Dxp_Framework_Ai_AiService_GetDefaultModel.md): it returnsnullon a miss so the caller can fall back or proceed without AI, whereas[GetDefaultModel](M_Spotfire_Dxp_Framework_Ai_AiService_GetDefaultModel.md)throws when nothing is configured. Combine with[HasModels](P_Spotfire_Dxp_Framework_Ai_AiService_HasModels.md)to tell an unconfigured service

            apart from a configured one where no model matched the requested tags.
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[AiService Class](T_Spotfire_Dxp_Framework_Ai_AiService.md)[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)