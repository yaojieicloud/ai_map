# Spotfire.Dxp.Application.Insights Namespace

| Spotfire.Dxp.Application.Insights Namespace | Spotfire 15.1 API Reference |
| --- | --- |

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [ActionInsight](T_Spotfire_Dxp_Application_Insights_ActionInsight.md) | Represents an insight with a delegate action that is invoked on the application thread when the user selects it. This is the C# extension API counterpart to ActionModInsight, which is used by action mods. |
|   | [ActionInsightBase](T_Spotfire_Dxp_Application_Insights_ActionInsightBase.md) | Base class for agent findings that the panel presents directly as a card with a title, explanation, and optional image. Most subclasses execute an action when the user selects them (see ActionInsight and ActionModInsight); TextInsight is purely informational and has no action. |
|   | [ActionModInsight](T_Spotfire_Dxp_Application_Insights_ActionModInsight.md) | Represents an insight produced by an agent in an action mod. |
|   | [AgentInsight](T_Spotfire_Dxp_Application_Insights_AgentInsight.md) | Base class for insights produced by AI-powered insight agents. These insights typically execute actions when selected by the user. |
|   | [DocumentInsightAgent](T_Spotfire_Dxp_Application_Insights_DocumentInsightAgent.md) | Defines the contract for a custom insight agent that analyzes the analysis as a whole. Implementations run in a background thread with asynchronous progress and operate on a document snapshot provided by the DocumentInsightAgentContext. |
|   | [DocumentInsightAgentContext](T_Spotfire_Dxp_Application_Insights_DocumentInsightAgentContext.md) | Provides the execution context for a DocumentInsightAgent. The context is created inside a snapshot read callback, so all document node properties are snapshot nodes that can be accessed directly without additional snapshot reads. |
|   | [DocumentInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_DocumentInsightAgentFactory.md) | Factory class for document insight agents. |
|   | [InsightAgent](T_Spotfire_Dxp_Application_Insights_InsightAgent.md) | Abstract base class for all insight agents. An insight agent discovers insights from document data and returns them to the user. Do not use this class directly, instead use CustomMarkingInsightAgent, CustomVisualInsightAgent or CustomDocumentInsightAgent. |
|   | [InsightAgentFactory](T_Spotfire_Dxp_Application_Insights_InsightAgentFactory.md) | Abstract base factory class for insight agents. Do not use this class directly, instead use CustomMarkingInsightAgentFactoryT, CustomVisualInsightAgentFactoryT or CustomDocumentInsightAgentFactoryT. |
|   | [InsightBase](T_Spotfire_Dxp_Application_Insights_InsightBase.md) | Common interface for all insight results, whether produced by classic insight modules or by AI-powered insight agents. |
|   | [InsightImage](T_Spotfire_Dxp_Application_Insights_InsightImage.md) | Contains settings for the image or icon to show for an insight. |
|   | [MarkingInsightAgent](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgent.md) | Defines the contract for a custom insight agent that analyzes marked data. Implementations run in a background thread with asynchronous progress and operate on a document snapshot provided by the MarkingInsightAgentContext. |
|   | [MarkingInsightAgentContext](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext.md) | Provides the execution context for a MarkingInsightAgent. The context is created inside a snapshot read callback, so all document node properties are snapshot nodes that can be accessed directly without additional snapshot reads. |
|   | [MarkingInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgentFactory.md) | Factory class for marking insight agents. |
|   | [TextInsight](T_Spotfire_Dxp_Application_Insights_TextInsight.md) | Represents an informational finding that presents text only and has no action to apply. Unlike ActionInsight and ActionModInsight it is not interactive: the panel renders its title and explanation as plain text, without a hover effect, pointer cursor, tooltip, or click-to-apply behaviour. It may still carry a static InsightImage icon as a visual cue (for example to highlight a pattern). Use it for findings that report an answer (for example a how-to or documentation answer) rather than a change to the document. |
|   | [UserInteraction](T_Spotfire_Dxp_Application_Insights_UserInteraction.md) | Provides methods for an insight agent to interact with the user, including reporting progress and prompting for input. |
|   | [UserQuestionOption](T_Spotfire_Dxp_Application_Insights_UserQuestionOption.md) | Option to present to the user when prompting via UserInteraction. |
|   | [VisualInsightAgent](T_Spotfire_Dxp_Application_Insights_VisualInsightAgent.md) | Defines the contract for a custom insight agent that analyzes a visualization. Implementations run in a background thread with asynchronous progress and operate on a document snapshot provided by the VisualInsightAgentContext. |
|   | [VisualInsightAgentContext](T_Spotfire_Dxp_Application_Insights_VisualInsightAgentContext.md) | Provides the execution context for a VisualInsightAgent. The context is created inside a snapshot read callback, so all document node properties are snapshot nodes that can be accessed directly without additional snapshot reads. |
|   | [VisualInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_VisualInsightAgentFactory.md) | Factory class for visual insight agents. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [InsightImageType](T_Spotfire_Dxp_Application_Insights_InsightImageType.md) | Defines the types of images that can be shown for an insight. |
