"""DTO モデル (自動生成)。元: work/out/dto_fields.tsv"""
from __future__ import annotations

from typing import Any, Optional

from pydantic import Field

from .models import ZetaModel

class ABRequestableFeature(ZetaModel):
    pass

class ACHIEVE_LEVEL(ZetaModel):
    get: Optional[Any] = Field(default=None, alias='get')

class ADD_PAYMENT_INFO(ZetaModel):
    pass

class ADD_TO_CART(ZetaModel):
    pass

class ADD_TO_WISHLIST(ZetaModel):
    pass

class ALL(ZetaModel):
    pass

class ALLOWED_PROPS(ZetaModel):
    pass

class ANIMATION(ZetaModel):
    pass

class ANONYMOUS(ZetaModel):
    constructor: Optional[Any] = Field(default=None, alias='constructor')

class ATTModalContext(ZetaModel):
    pass

class AbortController(ZetaModel):
    pass

class AbortSignal(ZetaModel):
    pass

class AbusingBlockReason(ZetaModel):
    pass

class AbusingBlockTarget(ZetaModel):
    pass

class AdBlockStore(ZetaModel):
    pass

class AdNudgeShownContentList(ZetaModel):
    pass

class AdNudgeVariantCounter(ZetaModel):
    pass

class AdOnboarding(ZetaModel):
    pass

class AdOnboardingSdkDeepLinksFetchedAt(ZetaModel):
    pass

class AdPopcornOfferwallRewardResponse(ZetaModel):
    pass

class AddTagOneTimeGuideShown(ZetaModel):
    pass

class AndroidAgeRangeSource(ZetaModel):
    pass

class AndroidAgeSignalsStatus(ZetaModel):
    pass

class AndroidSignificantChangeStatus(ZetaModel):
    pass

class AndroidSoftInputModes(ZetaModel):
    pass

class AndroidUserStatus(ZetaModel):
    pass

class AnimatedWrap(ZetaModel):
    pass

class AnnouncementApiDto(ZetaModel):
    pass

class AnnouncementBannerApiDto(ZetaModel):
    pass

class AnnouncementCategory(ZetaModel):
    pass

class AnnouncementSummaryApiDto(ZetaModel):
    pass

class AnonymousAcceptCookie(ZetaModel):
    pass

class AnonymousChatCountByRoom(ZetaModel):
    pass

class AppDownloadModalShown(ZetaModel):
    pass

class AppPushSettingApiDto(ZetaModel):
    pass

class AppPushSettingsApiDto(ZetaModel):
    pass

class AppPushTokenApiDto(ZetaModel):
    pass

class AppStoreNotificationRequest(ZetaModel):
    pass

class AppendContestSubmissionImagesRequest(ZetaModel):
    pass

class AppendContestSubmissionImagesResponse(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class AppendPlotAboutImagesRequest(ZetaModel):
    pass

class AppendPlotAboutImagesResponse(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class AppendPlotCharacterProfileImagesRequest(ZetaModel):
    pass

class AppendPlotCharacterProfileImagesResponse(ZetaModel):
    results: Optional[Any] = Field(default=None, alias='results')

class AppendPlotCoverImagesRequest(ZetaModel):
    pass

class AppendPlotCoverImagesResponse(ZetaModel):
    results: Optional[Any] = Field(default=None, alias='results')

class ApplyUnsignedRoundingMode(ZetaModel):
    pass

class AreaCoordinates(ZetaModel):
    pass

class ArrayCreate(ZetaModel):
    length: Optional[Any] = Field(default=None, alias='length')

class AutoCharge(ZetaModel):
    pass

class AutoPaymentOrderResponse(ZetaModel):
    pass

class AutoPaymentOrderStatus(ZetaModel):
    pass

class AutoPaymentPaymentMethodApiDto(ZetaModel):
    pass

class AutoPaymentProductApiDto(ZetaModel):
    pass

class AutoPaymentProvider(ZetaModel):
    pass

class AutoPaymentSettingResponse(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    product: Optional[Any] = Field(default=None, alias='product')
    cooldown_until: Optional[Any] = Field(default=None, alias='cooldownUntil')

class AutoPaymentSettingResponseSchedule(ZetaModel):
    next_scheduled_at: Optional[Any] = Field(default=None, alias='nextScheduledAt')

class AutoPaymentSettingResponseThreshold(ZetaModel):
    pass

class AutoPaymentTriggerType(ZetaModel):
    pass

class AvailableGenresResponse(ZetaModel):
    genres: Optional[Any] = Field(default=None, alias='genres')

class BACKGROUND_ANIMATION_DURATION(ZetaModel):
    pass

class BOOT_ACK_TIMEOUT_MS(ZetaModel):
    pass

class BRAND(ZetaModel):
    pass

class BUCKET_COUNT(ZetaModel):
    pass

class BUCKET_MS(ZetaModel):
    pass

class BUTTON_4(ZetaModel):
    pass

class BUTTON_5(ZetaModel):
    pass

class BannerApiDto(ZetaModel):
    click_action: Optional[Any] = Field(default=None, alias='clickAction')

class BannerType(ZetaModel):
    pass

class BestAvailableLocale(ZetaModel):
    pass

class Bevel(ZetaModel):
    pass

class Blob(ZetaModel):
    pass

class BlockHashtagRequest(ZetaModel):
    pass

class BlockPlotRequest(ZetaModel):
    pass

class BlockReasonType(ZetaModel):
    pass

class BlockType(ZetaModel):
    pass

class BlockUserRequest(ZetaModel):
    pass

class BlockedActivePlotApiDto(ZetaModel):
    pass

class BlockedDeletedPlotApiDto(ZetaModel):
    pass

class BlockedPlotApiDto(ZetaModel):
    pass

class BrandpayAgreeTermsRequest(ZetaModel):
    pass

class BrandpayAuthorizeRequest(ZetaModel):
    pass

class BrandpayAuthorizeResponse(ZetaModel):
    pass

class BrandpayConfirmRequest(ZetaModel):
    pass

class BrandpayCustomerResponse(ZetaModel):
    pass

class BrandpayCustomerStatus(ZetaModel):
    pass

class BrandpayOrderRequest(ZetaModel):
    pass

class BrandpayOrderResponse(ZetaModel):
    pass

class BrandpayTermResponse(ZetaModel):
    pass

class BrandpayTermsScope(ZetaModel):
    pass

class BubbleTheme(ZetaModel):
    pass

class Butt(ZetaModel):
    pass

class CALLBACK_MAX_AGE_MS(ZetaModel):
    pass

class CHECK_OUT(ZetaModel):
    pass

class COMPLETE_TUTORIAL(ZetaModel):
    pass

class CONTENTS(ZetaModel):
    pass

class CONTENT_CATEGORY(ZetaModel):
    pass

class CONTENT_ID(ZetaModel):
    pass

class CONTENT_MAX_LENGTH(ZetaModel):
    pass

class CONTENT_NAME(ZetaModel):
    pass

class CONTENT_TYPE(ZetaModel):
    pass

class CONTINUE(ZetaModel):
    pass

class CREATE_GROUP(ZetaModel):
    pass

class CREATE_ROLE(ZetaModel):
    pass

class CURRENCY(ZetaModel):
    pass

class CanCreateMessageVoiceResponse(ZetaModel):
    pass

class Candidate(ZetaModel):
    pass

class CandidateApiDto(ZetaModel):
    pass

class Card(ZetaModel):
    pass

class CharacterFacialImageApiDto(ZetaModel):
    pass

class CharacterFacialSetApiDto(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class CharacterFacialSettingApiDto(ZetaModel):
    pass

class CharacterInfoBoxInitialValue(ZetaModel):
    pass

class CharacterInfoBoxInitialValues(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class CharacterInfoBoxItemConfig(ZetaModel):
    pass

class CharacterInfoBoxItemConfigCondition(ZetaModel):
    pass

class CharacterInfoBoxItemConfigGoal(ZetaModel):
    pass

class CharacterInfoBoxItemConfigInnerThought(ZetaModel):
    pass

class CharacterInfoBoxItemConfigInventory(ZetaModel):
    pass

class CharacterInfoBoxItemConfigMood(ZetaModel):
    pass

class CharacterInfoBoxItemConfigOutfit(ZetaModel):
    pass

class CharacterInfoBoxItemConfigPose(ZetaModel):
    pass

class CharacterInfoBoxItemConfigRelationship(ZetaModel):
    pass

class CharacterInfoBoxItemType(ZetaModel):
    pass

class CharacterListOrderByInCreatorCenterDraft(ZetaModel):
    pass

class CharacterListOrderByInCreatorProfile(ZetaModel):
    pass

class CharacterListOrderByInMyCharacterList(ZetaModel):
    pass

class CharacterProfileGuideShown(ZetaModel):
    pass

class CharacterProfileSaveGuideShown(ZetaModel):
    pass

class CharacterRankingGender(ZetaModel):
    pass

class CharacterSkinApiDto(ZetaModel):
    pass

class CharacterSkinSettingApiDto(ZetaModel):
    pass

class CharacterVoiceSettingApiDto(ZetaModel):
    setting: Optional[Any] = Field(default=None, alias='setting')

class CharacterVoiceSettingWithDraftApiDto(ZetaModel):
    setting: Optional[Any] = Field(default=None, alias='setting')
    draft: Optional[Any] = Field(default=None, alias='draft')

class ChatAbusePenaltyAction(ZetaModel):
    pass

class ChatCompleteHaptic(ZetaModel):
    pass

class ChatCreateCandidateRequest(ZetaModel):
    pass

class ChatExampleChatRequest(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class ChatExampleContentRequest(ZetaModel):
    pass

class ChatExampleContentRequestTextRequest(ZetaModel):
    pass

class ChatExampleMessageRequest(ZetaModel):
    contents: Optional[Any] = Field(default=None, alias='contents')
    message_time: Optional[Any] = Field(default=None, alias='messageTime')

class ChatMessageReportCategoryApiDto(ZetaModel):
    pass

class ChatModelConfigApiDto(ZetaModel):
    coin_product: Optional[Any] = Field(default=None, alias='coinProduct')
    config: Optional[Any] = Field(default=None, alias='config')

class ChatModelConfigSettingApiDto(ZetaModel):
    plugins: Optional[Any] = Field(default=None, alias='plugins')

class ChatPenaltyNextAction(ZetaModel):
    pass

class ChatPenaltyNotice(ZetaModel):
    next: Optional[Any] = Field(default=None, alias='next')

class ChatProfileForRoomApiDto(ZetaModel):
    pass

class ChatProfileSelectGuideShown(ZetaModel):
    pass

class ChatRegenOptionRequest(ZetaModel):
    pass

class ChatRoomPenalty(ZetaModel):
    pass

class ChatSendMessageRequest(ZetaModel):
    pass

class ChatSendMessageRequestCyoaRequest(ZetaModel):
    pass

class ChatSendMessageRequestPluginRequest(ZetaModel):
    content: Optional[Any] = Field(default=None, alias='content')

class ChatSendMessageRequestTextRequest(ZetaModel):
    pass

class ChatSendOptionRequest(ZetaModel):
    pass

class ChatSendOptionRequestTextRequest(ZetaModel):
    pass

class ChatSnapshotImageApiDto(ZetaModel):
    pass

class ChatSnapshotImageStatus(ZetaModel):
    pass

class ChatStreamApiDto(ZetaModel):
    pass

class ChatStreamApiDtoAutoPaymentChargedApiDto(ZetaModel):
    pass

class ChatStreamApiDtoAutoPaymentRequestedApiDto(ZetaModel):
    pass

class ChatStreamApiDtoCandidateCompleteApiDto(ZetaModel):
    candidate: Optional[Any] = Field(default=None, alias='candidate')

class ChatStreamApiDtoChangeFacialApiDto(ZetaModel):
    pass

class ChatStreamApiDtoChatCompleteApiDto(ZetaModel):
    reply_message: Optional[Any] = Field(default=None, alias='replyMessage')
    request_message: Optional[Any] = Field(default=None, alias='requestMessage')

class ChatStreamApiDtoChatDetectAbusingApiDto(ZetaModel):
    penalty: Optional[Any] = Field(default=None, alias='penalty')

class ChatStreamApiDtoChatErrorApiDto(ZetaModel):
    pass

class ChatStreamApiDtoChatInProgressApiDto(ZetaModel):
    chunk_message: Optional[Any] = Field(default=None, alias='chunkMessage')

class ChatStreamApiDtoChatInterimCompleteApiDto(ZetaModel):
    pass

class ChatStreamApiDtoChatOptionCompleteApiDto(ZetaModel):
    reply_option: Optional[Any] = Field(default=None, alias='replyOption')

class ChatStreamApiDtoCyoaStreamApiDto(ZetaModel):
    data: Optional[Any] = Field(default=None, alias='data')

class ChatStreamApiDtoExampleChatCompleteApiDto(ZetaModel):
    reply_message: Optional[Any] = Field(default=None, alias='replyMessage')

class ChatStreamApiDtoPluginStreamApiDto(ZetaModel):
    data: Optional[Any] = Field(default=None, alias='data')

class ChatStreamApiDtoRecommendedMessageStreamCompleteApiDto(ZetaModel):
    reply_message: Optional[Any] = Field(default=None, alias='replyMessage')

class ChatWithdrawalSource(ZetaModel):
    pass

class CheckAbusingUserChatProfileRequest(ZetaModel):
    pass

class CheckAbusingUserChatProfileResponse(ZetaModel):
    pass

class CheckLorebookAbusingResponseField(ZetaModel):
    pass

class CheckLorebookContentsResponse(ZetaModel):
    pass

class CheckLorebookTitleResponse(ZetaModel):
    pass

class CheckPlotNameResponse(ZetaModel):
    pass

class CheckSignupRequest(ZetaModel):
    external_token: Optional[Any] = Field(default=None, alias='externalToken')

class CheckSignupResponse(ZetaModel):
    pass

class ChooseOptionResponse(ZetaModel):
    option: Optional[Any] = Field(default=None, alias='option')

class ChristmasDiscountPeriodResponse(ZetaModel):
    pass

class ChristmasFreePieceGrantResponse(ZetaModel):
    pass

class ChristmasFreePieceStatusResponse(ZetaModel):
    pass

class ClickAction(ZetaModel):
    pass

class CloneRoomRequest(ZetaModel):
    pass

class ClosedHomeSpecialCurationBanner(ZetaModel):
    pass

class ClosedSpecialCurationId(ZetaModel):
    pass

class CodaPayAutoPaymentChangePaymentMethodRequest(ZetaModel):
    pass

class CodaPayBindingCheckoutDebugRequest(ZetaModel):
    pass

class CodaPayChannel(ZetaModel):
    pass

class CodaPayChannelsResponse(ZetaModel):
    channels: Optional[Any] = Field(default=None, alias='channels')

class CodaPayCheckoutRequest(ZetaModel):
    pass

class CodaPayCheckoutResponse(ZetaModel):
    pass

class CodaPayNotificationAckApiDto(ZetaModel):
    pass

class CodaPayOrderResponse(ZetaModel):
    pass

class CodaPayPaymentMethodDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    removed_at: Optional[Any] = Field(default=None, alias='removedAt')

class CodaPayPostNotification(ZetaModel):
    shopper: Optional[Any] = Field(default=None, alias='shopper')
    payment_method: Optional[Any] = Field(default=None, alias='paymentMethod')

class CodaPayTokenChargeDebugRequest(ZetaModel):
    pass

class CodaPayTokenChargeDebugResponse(ZetaModel):
    pass

class CodaPayWallet(ZetaModel):
    pass

class CoinBalanceResponse(ZetaModel):
    pass

class CoinDailyRewardAmountResponse(ZetaModel):
    pass

class CoinDailyRewardLeftResponse(ZetaModel):
    pass

class CoinDailyRewardResponse(ZetaModel):
    pass

class CoinDepositDetailResponse(ZetaModel):
    payment_info: Optional[Any] = Field(default=None, alias='paymentInfo')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    expire_at: Optional[Any] = Field(default=None, alias='expireAt')

class CoinDepositType(ZetaModel):
    pass

class CoinExpirationApiDto(ZetaModel):
    expired_at: Optional[Any] = Field(default=None, alias='expiredAt')

class CoinProductApiDto(ZetaModel):
    pass

class CoinProductType(ZetaModel):
    pass

class CoinTransactionApiDto(ZetaModel):
    pass

class CoinTransactionApiDtoDeposit(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    expired_at: Optional[Any] = Field(default=None, alias='expiredAt')

class CoinTransactionApiDtoWithdrawal(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    metadata: Optional[Any] = Field(default=None, alias='metadata')

class CoinTransactionQueryType(ZetaModel):
    pass

class CoinUsageStatusResponse(ZetaModel):
    pass

class CoinWithdrawalMetadataPayload(ZetaModel):
    pass

class CoinWithdrawalMetadataPayloadChatExternalModel(ZetaModel):
    pass

class CoinWithdrawalMetadataPayloadPluginItem(ZetaModel):
    pass

class CoinWithdrawalMetadataPayloadRecommendedMessage(ZetaModel):
    pass

class CoinWithdrawalType(ZetaModel):
    pass

class CollapseNumberRange(ZetaModel):
    pass

class ColorDto(ZetaModel):
    pass

class CommentActivityApiDto(ZetaModel):
    pass

class CommentActivityComment(ZetaModel):
    target: Optional[Any] = Field(default=None, alias='target')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    snapshot: Optional[Any] = Field(default=None, alias='snapshot')
    frame4cut: Optional[Any] = Field(default=None, alias='frame4cut')

class CommentActivityLike(ZetaModel):
    comment_author: Optional[Any] = Field(default=None, alias='commentAuthor')
    target: Optional[Any] = Field(default=None, alias='target')
    liked_at: Optional[Any] = Field(default=None, alias='likedAt')

class CommentActivityParent(ZetaModel):
    pass

class CommentActivityReply(ZetaModel):
    parent_comment: Optional[Any] = Field(default=None, alias='parentComment')
    target: Optional[Any] = Field(default=None, alias='target')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    snapshot: Optional[Any] = Field(default=None, alias='snapshot')
    frame4cut: Optional[Any] = Field(default=None, alias='frame4cut')

class CommentActivityTarget(ZetaModel):
    pass

class CommentActivityUser(ZetaModel):
    pass

class CommentFrame4cutApiDto(ZetaModel):
    pass

class CommentSnapshotApiDto(ZetaModel):
    pass

class CommentTranslationApiDto(ZetaModel):
    pass

class Compiler(ZetaModel):
    pass

class ComposeColorFilter(ZetaModel):
    pass

class ComposeImageFilter(ZetaModel):
    pass

class ComposePathEffect(ZetaModel):
    pass

class ComputeExponent(ZetaModel):
    pass

class ComputeExponentForMagnitude(ZetaModel):
    pass

class Config(ZetaModel):
    pass

class ConsumedInitialURL(ZetaModel):
    pass

class ContactApiDto(ZetaModel):
    categories: Optional[Any] = Field(default=None, alias='categories')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class ContactAttachmentApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class ContactReplyApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class ContactStatus(ZetaModel):
    pass

class ContactSummaryApiDto(ZetaModel):
    categories: Optional[Any] = Field(default=None, alias='categories')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class Content(ZetaModel):
    pass

class ContestAppliedCount(ZetaModel):
    pass

class ContestCategoryApiDto(ZetaModel):
    pass

class ContestConsentItemApiDto(ZetaModel):
    pass

class ContestConsentType(ZetaModel):
    pass

class ContestEntryApiDto(ZetaModel):
    released_at: Optional[Any] = Field(default=None, alias='releasedAt')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class ContestResponse(ZetaModel):
    entry_open_at: Optional[Any] = Field(default=None, alias='entryOpenAt')
    entry_close_at: Optional[Any] = Field(default=None, alias='entryCloseAt')
    categories: Optional[Any] = Field(default=None, alias='categories')
    additional_consent_items: Optional[Any] = Field(default=None, alias='additionalConsentItems')
    applied_count_by_language: Optional[Any] = Field(default=None, alias='appliedCountByLanguage')
    judging_close_at: Optional[Any] = Field(default=None, alias='judgingCloseAt')

class ContestServingPhase(ZetaModel):
    pass

class ContestSubmissionContent(ZetaModel):
    sections: Optional[Any] = Field(default=None, alias='sections')

class ContestSubmissionContentItem(ZetaModel):
    pass

class ContestSubmissionContentItemImage(ZetaModel):
    pass

class ContestSubmissionContentItemText(ZetaModel):
    pass

class ContestSubmissionImageResult(ZetaModel):
    pass

class ContestSubmissionImageResultFailed(ZetaModel):
    pass

class ContestSubmissionImageResultSuccess(ZetaModel):
    pass

class ContestSubmissionSection(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ContestSubmissionSectionType(ZetaModel):
    pass

class ContestWinnerPlotApiDto(ZetaModel):
    creator: Optional[Any] = Field(default=None, alias='creator')

class Controller(ZetaModel):
    pass

class ConversationApiDto(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')
    cyoa_choices: Optional[Any] = Field(default=None, alias='cyoaChoices')

class ConversationApiDtoImage(ZetaModel):
    pass

class ConversationApiDtoInfoBox(ZetaModel):
    info_box: Optional[Any] = Field(default=None, alias='infoBox')

class ConversationApiDtoMessageApiDto(ZetaModel):
    pass

class ConversationApiDtoPlugin(ZetaModel):
    data: Optional[Any] = Field(default=None, alias='data')

class ConversationApiDtoText(ZetaModel):
    pass

class CountContactResponse(ZetaModel):
    pass

class CountPlotScrappedResponse(ZetaModel):
    pass

class CoverUpdatePopupShown(ZetaModel):
    pass

class CreateAndSelectUserPlotChatProfileRequest(ZetaModel):
    pass

class CreateAutoPaymentSettingRequest(ZetaModel):
    pass

class CreateAutoPaymentSettingRequestSchedule(ZetaModel):
    pass

class CreateAutoPaymentSettingRequestThreshold(ZetaModel):
    pass

class CreateChatMessageReportRequest(ZetaModel):
    pass

class CreateChatSnapshotImageOpinionRequest(ZetaModel):
    pass

class CreateCodaPayAutoPaymentSettingRequest(ZetaModel):
    pass

class CreateContactAttachmentRequest(ZetaModel):
    pass

class CreateContactReplyRequest(ZetaModel):
    pass

class CreateContactRequest(ZetaModel):
    pass

class CreateCreatorPluginEventRequest(ZetaModel):
    content: Optional[Any] = Field(default=None, alias='content')

class CreateFeedPostCommentRequest(ZetaModel):
    pass

class CreateFrame4cutRequest(ZetaModel):
    partner: Optional[Any] = Field(default=None, alias='partner')

class CreateLorebookItemRequest(ZetaModel):
    pass

class CreateLorebookRequest(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class CreateMessageBookmarkRequest(ZetaModel):
    pass

class CreateOshikoreReportRequest(ZetaModel):
    pass

class CreateOshikoreSessionRequest(ZetaModel):
    pass

class CreatePlotCommentRequest(ZetaModel):
    pass

class CreatePlotCommentResponse(ZetaModel):
    comment: Optional[Any] = Field(default=None, alias='comment')

class CreatePlotReportRequest(ZetaModel):
    pass

class CreatePluginEventRequest(ZetaModel):
    content: Optional[Any] = Field(default=None, alias='content')

class CreateRoomIntent(ZetaModel):
    pass

class CreateRoomRequest(ZetaModel):
    chat_profile: Optional[Any] = Field(default=None, alias='chatProfile')

class CreateSavedRoomRequest(ZetaModel):
    pass

class CreateUserChatProfileImageResponse(ZetaModel):
    pass

class CreateUserChatProfileRequest(ZetaModel):
    pass

class CreateUserPlotChatProfileImageResponse(ZetaModel):
    pass

class CreateUserReportRequest(ZetaModel):
    pass

class CreateUserRequest(ZetaModel):
    external_token: Optional[Any] = Field(default=None, alias='externalToken')
    store_age_signal: Optional[Any] = Field(default=None, alias='storeAgeSignal')

class CreateWithdrawalRequest(ZetaModel):
    pass

class CreateZwitterMessageRequest(ZetaModel):
    pass

class CreateZwitterMessageResponse(ZetaModel):
    pass

class CreatedAtAsc(ZetaModel):
    pass

class CreatedAtDesc(ZetaModel):
    pass

class CreationStampBoardApiDto(ZetaModel):
    start_at: Optional[Any] = Field(default=None, alias='startAt')
    end_at: Optional[Any] = Field(default=None, alias='endAt')

class CreationStampDeadlinePopupShownDate(ZetaModel):
    pass

class CreatorAssistantBriefApiDto(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')

class CreatorAssistantBriefCharacterApiDto(ZetaModel):
    pass

class CreatorAssistantBriefCharacterOptionApiDto(ZetaModel):
    pass

class CreatorAssistantBriefFieldOptionApiDto(ZetaModel):
    pass

class CreatorAssistantBriefJobResponse(ZetaModel):
    options: Optional[Any] = Field(default=None, alias='options')
    characters: Optional[Any] = Field(default=None, alias='characters')

class CreatorAssistantBriefQuotaResponse(ZetaModel):
    situation: Optional[Any] = Field(default=None, alias='situation')
    backstory: Optional[Any] = Field(default=None, alias='backstory')
    characters: Optional[Any] = Field(default=None, alias='characters')
    plot: Optional[Any] = Field(default=None, alias='plot')

class CreatorAssistantCharacterInputApiDto(ZetaModel):
    pass

class CreatorAssistantChatProfileApiDto(ZetaModel):
    pass

class CreatorAssistantConceptCharacterApiDto(ZetaModel):
    pass

class CreatorAssistantConceptOptionApiDto(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')

class CreatorAssistantGenerateBackstoriesRequest(ZetaModel):
    brief: Optional[Any] = Field(default=None, alias='brief')

class CreatorAssistantGenerateBackstoriesResponse(ZetaModel):
    options: Optional[Any] = Field(default=None, alias='options')

class CreatorAssistantGenerateBriefPlotRequest(ZetaModel):
    brief: Optional[Any] = Field(default=None, alias='brief')

class CreatorAssistantGenerateCharacterImageRequest(ZetaModel):
    pass

class CreatorAssistantGenerateCharacterImageResponse(ZetaModel):
    pass

class CreatorAssistantGenerateCharactersRequest(ZetaModel):
    brief: Optional[Any] = Field(default=None, alias='brief')

class CreatorAssistantGenerateCharactersResponse(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')

class CreatorAssistantGenerateConceptsRequest(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')

class CreatorAssistantGenerateConceptsResponse(ZetaModel):
    image_analyses: Optional[Any] = Field(default=None, alias='imageAnalyses')
    concepts: Optional[Any] = Field(default=None, alias='concepts')

class CreatorAssistantGeneratePlotRequest(ZetaModel):
    selected_concept: Optional[Any] = Field(default=None, alias='selectedConcept')
    image_analyses: Optional[Any] = Field(default=None, alias='imageAnalyses')

class CreatorAssistantGeneratePlotResponse(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')
    intros: Optional[Any] = Field(default=None, alias='intros')
    chat_profiles: Optional[Any] = Field(default=None, alias='chatProfiles')

class CreatorAssistantGenerateSituationsRequest(ZetaModel):
    brief: Optional[Any] = Field(default=None, alias='brief')

class CreatorAssistantGenerateSituationsResponse(ZetaModel):
    options: Optional[Any] = Field(default=None, alias='options')

class CreatorAssistantImageAnalysisApiDto(ZetaModel):
    pass

class CreatorAssistantPlotCharacterApiDto(ZetaModel):
    pass

class CreatorAssistantPlotConversationApiDto(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class CreatorAssistantPlotIntroApiDto(ZetaModel):
    conversation: Optional[Any] = Field(default=None, alias='conversation')

class CreatorAssistantPlotJobStatusResponse(ZetaModel):
    pass

class CreatorAssistantPlotJobStatusResponseCompleted(ZetaModel):
    result: Optional[Any] = Field(default=None, alias='result')

class CreatorAssistantPlotJobStatusResponseFailed(ZetaModel):
    pass

class CreatorAssistantPlotJobStatusResponseInProgress(ZetaModel):
    pass

class CreatorAssistantPlotJobStatusResponsePending(ZetaModel):
    pass

class CreatorAssistantPlotMessageApiDto(ZetaModel):
    pass

class CreatorAssistantQuotaDetailResponse(ZetaModel):
    pass

class CreatorAssistantQuotaResponse(ZetaModel):
    concept: Optional[Any] = Field(default=None, alias='concept')
    plot: Optional[Any] = Field(default=None, alias='plot')

class CreatorAssistantRequestBriefOptionsRequest(ZetaModel):
    brief: Optional[Any] = Field(default=None, alias='brief')

class CreatorAssistantStyleApiDto(ZetaModel):
    pass

class CreatorAssistantStylesResponse(ZetaModel):
    styles: Optional[Any] = Field(default=None, alias='styles')

class CreatorAssistantSubmitBriefJobResponse(ZetaModel):
    pass

class CreatorAssistantSubmitPlotJobResponse(ZetaModel):
    pass

class CreatorAssistantUploadImageRequest(ZetaModel):
    pass

class CreatorAssistantUploadImageResponse(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class CreatorAssistantVibeApiDto(ZetaModel):
    pass

class CreatorAssistantVibesResponse(ZetaModel):
    vibes: Optional[Any] = Field(default=None, alias='vibes')

class CreatorCenterActiveTab(ZetaModel):
    pass

class CreatorCenterActiveTopTab(ZetaModel):
    pass

class CreatorCommentApiDto(ZetaModel):
    author: Optional[Any] = Field(default=None, alias='author')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    edited_at: Optional[Any] = Field(default=None, alias='editedAt')
    snapshot: Optional[Any] = Field(default=None, alias='snapshot')
    frame4cut: Optional[Any] = Field(default=None, alias='frame4cut')
    parent_comment: Optional[Any] = Field(default=None, alias='parentComment')

class CreatorDashboardPlotStatsApiDto(ZetaModel):
    pass

class CreatorDashboardPlotStatsApiDtoChartDateEntry(ZetaModel):
    pass

class CreatorDashboardPlotStatsApiDtoEvaluatedEntryDouble(ZetaModel):
    pass

class CreatorDashboardPlotStatsApiDtoEvaluatedEntryLong(ZetaModel):
    pass

class CreatorDashboardPlotStatsApiDtoEvaluatedEntryV2Double(ZetaModel):
    pass

class CreatorDashboardPlotStatsApiDtoEvaluatedEntryV2Long(ZetaModel):
    pass

class CreatorDashboardPlotStatsApiDtoLanguageScopeStats(ZetaModel):
    stats: Optional[Any] = Field(default=None, alias='stats')

class CreatorDashboardPlotStatsApiDtoScopeStats(ZetaModel):
    pass

class CreatorDashboardSummaryApiDto(ZetaModel):
    recent_plot: Optional[Any] = Field(default=None, alias='recentPlot')
    recent_plot_stat_increase: Optional[Any] = Field(default=None, alias='recentPlotStatIncrease')

class CreatorDashboardSummaryApiDtoPlotStatIncreaseApiDto(ZetaModel):
    pass

class CreatorFeedWriteStatusResponse(ZetaModel):
    post_blocked_until: Optional[Any] = Field(default=None, alias='postBlockedUntil')
    comment_blocked_until: Optional[Any] = Field(default=None, alias='commentBlockedUntil')

class CreatorFollowApiDto(ZetaModel):
    pass

class CreatorModeStatsApiDto(ZetaModel):
    pass

class CreatorPlotReviewState(ZetaModel):
    pass

class CreatorPluginEventCreatedResponse(ZetaModel):
    pass

class CreatorReactionApiDto(ZetaModel):
    author: Optional[Any] = Field(default=None, alias='author')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class CreatorReactionApiDtoFeedPostComment(ZetaModel):
    pass

class CreatorReactionApiDtoPlotComment(ZetaModel):
    frame4cut: Optional[Any] = Field(default=None, alias='frame4cut')

class CreatorReactionAuthorApiDto(ZetaModel):
    pass

class CreatorReactionSource(ZetaModel):
    pass

class CreatorReactionsLastCheckedAt(ZetaModel):
    pass

class CreatorSearchApiDto(ZetaModel):
    pass

class CreatorSearchOrder(ZetaModel):
    pass

class CreatorStatsApiDto(ZetaModel):
    pass

class CreatorStatsWithDeltaApiDto(ZetaModel):
    plot_stats: Optional[Any] = Field(default=None, alias='plotStats')
    lorebook_stats: Optional[Any] = Field(default=None, alias='lorebookStats')

class CreatorStatsWithDeltaApiDtoLorebookStatDeltaApiDto(ZetaModel):
    pass

class CreatorStatsWithDeltaApiDtoPlotStatDeltaApiDto(ZetaModel):
    pass

class CropAnchor(ZetaModel):
    pass

class CropImageRequest(ZetaModel):
    crop_coordinates: Optional[Any] = Field(default=None, alias='cropCoordinates')

class CropImageResponse(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class Currency(ZetaModel):
    pass

class CustomRegenTooltipShown(ZetaModel):
    pass

class CyoaChoice(ZetaModel):
    pass

class CyoaChoices(ZetaModel):
    choices: Optional[Any] = Field(default=None, alias='choices')

class CyoaEventApiData(ZetaModel):
    pass

class CyoaEventApiDataComplete(ZetaModel):
    choices: Optional[Any] = Field(default=None, alias='choices')

class CyoaEventApiDataDetected(ZetaModel):
    pass

class CyoaEventApiDataFailed(ZetaModel):
    pass

class CyoaSetting(ZetaModel):
    pass

class CyoaType(ZetaModel):
    pass

class DEFAULT_POLL_DURATION_MINUTES(ZetaModel):
    pass

class DEFAULT_PURCHASE_RETRY_DELAY_MS(ZetaModel):
    pass

class DESCRIPTION(ZetaModel):
    pass

class DESCRIPTION_MAX_LENGTH(ZetaModel):
    pass

class DOCUMENT_LOAD_TIMEOUT_MS(ZetaModel):
    pass

class DOMException(ZetaModel):
    pass

class DOMRectList_public(ZetaModel):
    pass

class DONE(ZetaModel):
    pass

class DURATION_DAYS(ZetaModel):
    pass

class DailyQuizEnabledResponse(ZetaModel):
    pass

class DailyQuizResponse(ZetaModel):
    pass

class DailyQuizResponseQuestion(ZetaModel):
    question: Optional[Any] = Field(default=None, alias='question')

class DailyQuizResponseResult(ZetaModel):
    pass

class DailyQuizResponseSelected(ZetaModel):
    question: Optional[Any] = Field(default=None, alias='question')
    selection: Optional[Any] = Field(default=None, alias='selection')
    available_at: Optional[Any] = Field(default=None, alias='availableAt')
    reward_until: Optional[Any] = Field(default=None, alias='rewardUntil')

class DailyQuizWinnerApiDto(ZetaModel):
    reward: Optional[Any] = Field(default=None, alias='reward')

class DailyQuizWinnersResponse(ZetaModel):
    winners: Optional[Any] = Field(default=None, alias='winners')

class DateFromTime(ZetaModel):
    pass

class Day(ZetaModel):
    pass

class DayFromYear(ZetaModel):
    pass

class DayWithinYear(ZetaModel):
    pass

class DaysInYear(ZetaModel):
    pass

class DebugGetAppPushTokenResponse(ZetaModel):
    tokens: Optional[Any] = Field(default=None, alias='tokens')

class DebugInferencePushResponse(ZetaModel):
    tokens: Optional[Any] = Field(default=None, alias='tokens')

class DebugInfoVisible(ZetaModel):
    pass

class DebugMode(ZetaModel):
    pass

class DebugPlotPushRequest(ZetaModel):
    pass

class DebugPushResultApiDto(ZetaModel):
    pass

class DebugSendAppPushRequest(ZetaModel):
    pass

class DecideOshikoreCandidateRequest(ZetaModel):
    pass

class DeleteAppPushTokenRequest(ZetaModel):
    pass

class DeleteAutoPaymentSettingRequest(ZetaModel):
    pass

class DeleteMessageRequest(ZetaModel):
    message_pointer: Optional[Any] = Field(default=None, alias='messagePointer')

class DeleteMessageResponse(ZetaModel):
    room: Optional[Any] = Field(default=None, alias='room')

class DeletePlotAboutImagesRequest(ZetaModel):
    pass

class DeletePlotCharacterImageRequest(ZetaModel):
    pass

class DeletePlotCoverImageRequest(ZetaModel):
    pass

class DeletePlotIntroImagesRequest(ZetaModel):
    pass

class DeletePlotProfileImageSavedResultsRequest(ZetaModel):
    pass

class DetailedLorebookWithItemsApiDto(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    creator: Optional[Any] = Field(default=None, alias='creator')
    stats: Optional[Any] = Field(default=None, alias='stats')

class DetailedPlotApiDto(ZetaModel):
    pass

class DevServer(ZetaModel):
    pass

class DevelopmentStyle(ZetaModel):
    pass

class DeviceId(ZetaModel):
    pass

class DiceThemeApiDto(ZetaModel):
    pass

class DiceThemeListResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class Difficulty(ZetaModel):
    pass

class DiscoveryUserCondition(ZetaModel):
    pass

class DoNotSuicide(ZetaModel):
    pass

class Draft(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')
    chat_profiles: Optional[Any] = Field(default=None, alias='chatProfiles')
    example_conversation: Optional[Any] = Field(default=None, alias='exampleConversation')
    about: Optional[Any] = Field(default=None, alias='about')
    intros: Optional[Any] = Field(default=None, alias='intros')

class DrawAtlas(ZetaModel):
    pass

class DrawBox(ZetaModel):
    pass

class DrawCircle(ZetaModel):
    pass

class DrawDiffRect(ZetaModel):
    pass

class DrawGlyphs(ZetaModel):
    pass

class DrawImage(ZetaModel):
    pass

class DrawImageSVG(ZetaModel):
    pass

class DrawLine(ZetaModel):
    pass

class DrawOval(ZetaModel):
    pass

class DrawPaint(ZetaModel):
    pass

class DrawParagraph(ZetaModel):
    pass

class DrawPatch(ZetaModel):
    pass

class DrawPath(ZetaModel):
    pass

class DrawPicture(ZetaModel):
    pass

class DrawPoints(ZetaModel):
    pass

class DrawRRect(ZetaModel):
    pass

class DrawRect(ZetaModel):
    pass

class DrawSkottie(ZetaModel):
    pass

class DrawText(ZetaModel):
    pass

class DrawTextBlob(ZetaModel):
    pass

class DrawTextPath(ZetaModel):
    pass

class DrawVertices(ZetaModel):
    pass

class EMPTY(ZetaModel):
    pass

class ENTRY_SESSION_TTL_MS(ZetaModel):
    pass

class EVENT_TARGET_GET_DECLARATIVE_LISTENER_KEY(ZetaModel):
    pass

class EVENT_TARGET_GET_THE_PARENT_KEY(ZetaModel):
    pass

class EXIT(ZetaModel):
    pass

class EXPO_ROUTER_ERROR_BOUNDARY_INTEGRATION_NAME(ZetaModel):
    pass

class EXTERNAL_ENTRY_WINDOW_MS(ZetaModel):
    pass

class EnterContestRequest(ZetaModel):
    pass

class Error(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class ErrorMessage(ZetaModel):
    message: Optional[Any] = Field(default=None, alias='message')
    messages: Optional[Any] = Field(default=None, alias='messages')

class ErrorResponse(ZetaModel):
    data: Optional[Any] = Field(default=None, alias='data')

class ErrorResponseData(ZetaModel):
    pass

class EstimateVoicePriceRequest(ZetaModel):
    pass

class EvaluationLevel(ZetaModel):
    pass

class EventBadge(ZetaModel):
    pass

class EventModal(ZetaModel):
    pass

class ExampleConversationApiDto(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class ExampleConversationApiDtoMessageDto(ZetaModel):
    pass

class ExampleConversationGuideHidden(ZetaModel):
    pass

class ExampleMessageApiDto(ZetaModel):
    contents: Optional[Any] = Field(default=None, alias='contents')
    message_time: Optional[Any] = Field(default=None, alias='messageTime')

class ExampleMessageApiDtoContentApiDto(ZetaModel):
    pass

class ExampleMessageApiDtoTextApiDto(ZetaModel):
    pass

class ExceptionCode(ZetaModel):
    pass

class ExposureLabel(ZetaModel):
    pass

class ExternalLink(ZetaModel):
    pass

class ExternalToken(ZetaModel):
    pass

class FAILED_ACK_TIMEOUT_MS(ZetaModel):
    pass

class FEED_LIST_PAGE_LIMIT(ZetaModel):
    pass

class FacialImage(ZetaModel):
    pass

class FacialImageGuideShown(ZetaModel):
    pass

class FaqApiDto(ZetaModel):
    category: Optional[Any] = Field(default=None, alias='category')

class FaqDetailApiDto(ZetaModel):
    category: Optional[Any] = Field(default=None, alias='category')
    feedback: Optional[Any] = Field(default=None, alias='feedback')

class FaqFeedbackApiDto(ZetaModel):
    pass

class FaqFeedbackRequest(ZetaModel):
    pass

class FaqFeedbackType(ZetaModel):
    pass

class FaqSummaryApiDto(ZetaModel):
    category: Optional[Any] = Field(default=None, alias='category')

class FeatureFlagResponse(ZetaModel):
    pass

class FeatureFlagsResponse(ZetaModel):
    pass

class FeedCurationSectionApiDto(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    plots: Optional[Any] = Field(default=None, alias='plots')

class FeedPostApiDto(ZetaModel):
    pass

class FeedPostBlockApiDto(ZetaModel):
    pass

class FeedPostBlockApiDtoImage(ZetaModel):
    pass

class FeedPostBlockApiDtoPlot(ZetaModel):
    pass

class FeedPostBlockApiDtoPoll(ZetaModel):
    ends_at: Optional[Any] = Field(default=None, alias='endsAt')
    options: Optional[Any] = Field(default=None, alias='options')

class FeedPostBlockApiDtoPollOption(ZetaModel):
    pass

class FeedPostBlockApiDtoText(ZetaModel):
    pass

class FeedPostCommentApiDto(ZetaModel):
    author: Optional[Any] = Field(default=None, alias='author')
    reply_preview: Optional[Any] = Field(default=None, alias='replyPreview')
    edited_at: Optional[Any] = Field(default=None, alias='editedAt')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class FeedPostCommentAuthorApiDto(ZetaModel):
    badge: Optional[Any] = Field(default=None, alias='badge')

class FeedPostCommentSort(ZetaModel):
    pass

class FeedPostCreatorApiDto(ZetaModel):
    badge: Optional[Any] = Field(default=None, alias='badge')

class FeedPostPollVoterApiDto(ZetaModel):
    voted_at: Optional[Any] = Field(default=None, alias='votedAt')

class FeedPostStatus(ZetaModel):
    pass

class FeedPostTranslationApiDto(ZetaModel):
    texts: Optional[Any] = Field(default=None, alias='texts')
    poll: Optional[Any] = Field(default=None, alias='poll')

class FeedbackButtonManager(ZetaModel):
    pass

class FeedbackForm(ZetaModel):
    style: Optional[Any] = Field(default=None, alias='style')

class FeedbackFormManager(ZetaModel):
    pass

class FeedbackRegenerateRequest(ZetaModel):
    pass

class FeedbackWidgetManager(ZetaModel):
    pass

class FiberProvider(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')

class FieldArray(ZetaModel):
    pass

class FileReader(ZetaModel):
    pass

class Fill(ZetaModel):
    pass

class FinishOshikoreSessionRequest(ZetaModel):
    pass

class FirstReplyNudgeClosed(ZetaModel):
    pass

class FirstTimeQuizLanding(ZetaModel):
    pass

class FollowNudgeStore(ZetaModel):
    pass

class FollowOrderByProperty(ZetaModel):
    pass

class FollowerApiDto(ZetaModel):
    follower: Optional[Any] = Field(default=None, alias='follower')

class FollowingCreatorApiDto(ZetaModel):
    following_creator: Optional[Any] = Field(default=None, alias='followingCreator')

class FooterContent(ZetaModel):
    pass

class FooterContentApiDto(ZetaModel):
    pass

class ForResurrectedPlotRecommendationType(ZetaModel):
    pass

class ForceTouchGesture(ZetaModel):
    pass

class ForceUpdateInfo(ZetaModel):
    update_button: Optional[Any] = Field(default=None, alias='updateButton')

class Form(ZetaModel):
    submit: Optional[Any] = Field(default=None, alias='submit')

class FormData(ZetaModel):
    pass

class FormProvider(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')

class FormState(ZetaModel):
    control: Optional[Any] = Field(default=None, alias='control')
    name: Optional[Any] = Field(default=None, alias='name')
    disabled: Optional[Any] = Field(default=None, alias='disabled')
    exact: Optional[Any] = Field(default=None, alias='exact')

class FormStateSubscribe(ZetaModel):
    pass

class FormatNumeric(ZetaModel):
    pass

class FormatNumericRange(ZetaModel):
    get_internal_slots: Optional[Any] = Field(default=None, alias='getInternalSlots')

class FormatNumericRangeToParts(ZetaModel):
    type_: Optional[Any] = Field(default=None, alias='type')
    value: Optional[Any] = Field(default=None, alias='value')
    source: Optional[Any] = Field(default=None, alias='source')
    result: Optional[Any] = Field(default=None, alias='result')

class FormatNumericToParts(ZetaModel):
    type_: Optional[Any] = Field(default=None, alias='type')
    value: Optional[Any] = Field(default=None, alias='value')

class FormatNumericToString(ZetaModel):
    rounded_number: Optional[Any] = Field(default=None, alias='roundedNumber')
    formatted_string: Optional[Any] = Field(default=None, alias='formattedString')

class Frame4cutApiDto(ZetaModel):
    pass

class Frame4cutAuthorApiDto(ZetaModel):
    pass

class Frame4cutCharacterApiDto(ZetaModel):
    pass

class Frame4cutChatProfileApiDto(ZetaModel):
    pass

class Frame4cutEventApiDto(ZetaModel):
    start_at: Optional[Any] = Field(default=None, alias='startAt')
    end_at: Optional[Any] = Field(default=None, alias='endAt')
    ranking_finalized_at: Optional[Any] = Field(default=None, alias='rankingFinalizedAt')
    video_prices: Optional[Any] = Field(default=None, alias='videoPrices')

class Frame4cutFailureReason(ZetaModel):
    pass

class Frame4cutFrameOptionApiDto(ZetaModel):
    open_at: Optional[Any] = Field(default=None, alias='openAt')
    previews: Optional[Any] = Field(default=None, alias='previews')

class Frame4cutFramePreviewApiDto(ZetaModel):
    pass

class Frame4cutLayout(ZetaModel):
    pass

class Frame4cutLayoutOptionApiDto(ZetaModel):
    pass

class Frame4cutLikeApiDto(ZetaModel):
    pass

class Frame4cutMyPlotRankingApiDto(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class Frame4cutMyRankApiDto(ZetaModel):
    pass

class Frame4cutOptionDefaultsApiDto(ZetaModel):
    pass

class Frame4cutOptionsApiDto(ZetaModel):
    layouts: Optional[Any] = Field(default=None, alias='layouts')
    pose_sets: Optional[Any] = Field(default=None, alias='poseSets')
    outfits: Optional[Any] = Field(default=None, alias='outfits')
    frames: Optional[Any] = Field(default=None, alias='frames')
    defaults: Optional[Any] = Field(default=None, alias='defaults')

class Frame4cutOutfitOptionApiDto(ZetaModel):
    open_at: Optional[Any] = Field(default=None, alias='openAt')

class Frame4cutPartnerApiDto(ZetaModel):
    pass

class Frame4cutPartnerRequest(ZetaModel):
    pass

class Frame4cutPartnerType(ZetaModel):
    pass

class Frame4cutPlotApiDto(ZetaModel):
    pass

class Frame4cutPlotSource(ZetaModel):
    pass

class Frame4cutPoseSetOptionApiDto(ZetaModel):
    open_at: Optional[Any] = Field(default=None, alias='openAt')

class Frame4cutQueueApiDto(ZetaModel):
    pass

class Frame4cutRankingApiDto(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    items: Optional[Any] = Field(default=None, alias='items')
    me: Optional[Any] = Field(default=None, alias='me')

class Frame4cutRankingCreatorApiDto(ZetaModel):
    pass

class Frame4cutRankingItemApiDto(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')
    creator: Optional[Any] = Field(default=None, alias='creator')
    user: Optional[Any] = Field(default=None, alias='user')

class Frame4cutRankingPlotApiDto(ZetaModel):
    pass

class Frame4cutRankingTab(ZetaModel):
    pass

class Frame4cutRankingUserApiDto(ZetaModel):
    pass

class Frame4cutRoomApiDto(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')
    last_message: Optional[Any] = Field(default=None, alias='lastMessage')
    last_message_at: Optional[Any] = Field(default=None, alias='lastMessageAt')

class Frame4cutRoomPlotApiDto(ZetaModel):
    pass

class Frame4cutRoomSort(ZetaModel):
    pass

class Frame4cutRoomsApiDto(ZetaModel):
    rooms: Optional[Any] = Field(default=None, alias='rooms')

class Frame4cutSelectedOptionsApiDto(ZetaModel):
    pass

class Frame4cutSetupApiDto(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')
    chat_profiles: Optional[Any] = Field(default=None, alias='chatProfiles')

class Frame4cutStatus(ZetaModel):
    pass

class Frame4cutSummaryApiDto(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')
    character: Optional[Any] = Field(default=None, alias='character')
    partner: Optional[Any] = Field(default=None, alias='partner')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class Frame4cutVideoApiDto(ZetaModel):
    pass

class Frame4cutVideoPricesApiDto(ZetaModel):
    pass

class Frame4cutVideoStatus(ZetaModel):
    pass

class Frame4cutWallPostApiDto(ZetaModel):
    author: Optional[Any] = Field(default=None, alias='author')
    character: Optional[Any] = Field(default=None, alias='character')
    plot: Optional[Any] = Field(default=None, alias='plot')
    posted_at: Optional[Any] = Field(default=None, alias='postedAt')

class Frame4cutWallPostStatus(ZetaModel):
    pass

class Frame4cutWallSort(ZetaModel):
    pass

class Frame4cutWallStateApiDto(ZetaModel):
    pass

class GENERATE_LEAD(ZetaModel):
    pass

class Gender(ZetaModel):
    pass

class GenerateProfileImageTagsRequestV2(ZetaModel):
    crop_coordinates: Optional[Any] = Field(default=None, alias='cropCoordinates')

class GenerateProfileImageTagsResponse(ZetaModel):
    pass

class GenreInfo(ZetaModel):
    pass

class GenreWithPlots(ZetaModel):
    representative_plots: Optional[Any] = Field(default=None, alias='representativePlots')

class GetABExperimentByDeviceResponse(ZetaModel):
    pass

class GetABExperimentByFeatureResponse(ZetaModel):
    pass

class GetABExperimentResponse(ZetaModel):
    pass

class GetBannerAnnouncementResponse(ZetaModel):
    announcement: Optional[Any] = Field(default=None, alias='announcement')

class GetChatMessageMetadataByDebugResponse(ZetaModel):
    abusing_scores: Optional[Any] = Field(default=None, alias='abusingScores')

class GetChatModelByDebugResponse(ZetaModel):
    abusing_scores: Optional[Any] = Field(default=None, alias='abusingScores')

class GetChatModelByDebugResponseAbusingScore(ZetaModel):
    pass

class GetConnectedExternalPlatformsResponse(ZetaModel):
    pass

class GetContestSubmissionResponse(ZetaModel):
    content: Optional[Any] = Field(default=None, alias='content')
    submitted_at: Optional[Any] = Field(default=None, alias='submittedAt')

class GetCreateCharacterVoicePriceResponse(ZetaModel):
    pass

class GetCreatorFollowResponse(ZetaModel):
    follow: Optional[Any] = Field(default=None, alias='follow')

class GetCreatorPoolParticipationStatusResponse(ZetaModel):
    pass

class GetCreatorSearchAutocompleteResponse(ZetaModel):
    creator: Optional[Any] = Field(default=None, alias='creator')

class GetCreatorSearchCountResponse(ZetaModel):
    pass

class GetDefaultOnboardingScenesResponse(ZetaModel):
    scenes: Optional[Any] = Field(default=None, alias='scenes')

class GetFollowingCreatorCountResponse(ZetaModel):
    pass

class GetLatestDiscoveryTabUpdatedAtResponse(ZetaModel):
    latest_updated_at: Optional[Any] = Field(default=None, alias='latestUpdatedAt')

class GetLatestNotificationUpdatedAtResponse(ZetaModel):
    pass

class GetLayoutResponse(ZetaModel):
    pass

class GetOriginalPlotCharacterImageResponse(ZetaModel):
    pass

class GetOriginalPlotChatProfileImageResponse(ZetaModel):
    pass

class GetOriginalPlotCoverImageResponse(ZetaModel):
    pass

class GetPlotCountByHashtagResponse(ZetaModel):
    pass

class GetPlotCountByKeywordResponse(ZetaModel):
    pass

class GetPlotIdResponse(ZetaModel):
    pass

class GetPlotProfileImageGenerationJobResponse(ZetaModel):
    pass

class GetPlotProfileImageGenerationResultListResponse(ZetaModel):
    profile_images: Optional[Any] = Field(default=None, alias='profileImages')

class GetPlotProfileImageGenerationResultResponse(ZetaModel):
    style: Optional[Any] = Field(default=None, alias='style')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class GetPlotProfileImageGenerationSavedResultCountResponse(ZetaModel):
    pass

class GetPlotProfileImageGenerationSavedResultListResponse(ZetaModel):
    profile_images: Optional[Any] = Field(default=None, alias='profileImages')

class GetPlotProfileImageGenerationSavedResultResponse(ZetaModel):
    style: Optional[Any] = Field(default=None, alias='style')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    expired_at: Optional[Any] = Field(default=None, alias='expiredAt')

class GetPlotProfileImageGenerationStyleListResponse(ZetaModel):
    styles: Optional[Any] = Field(default=None, alias='styles')

class GetPlotProfileImagePredefinedTagsListResponse(ZetaModel):
    tags: Optional[Any] = Field(default=None, alias='tags')

class GetPlotProfileImagePredefinedTagsResponse(ZetaModel):
    category: Optional[Any] = Field(default=None, alias='category')
    tags: Optional[Any] = Field(default=None, alias='tags')

class GetPlotProfileImagePromptTranslationResponse(ZetaModel):
    pass

class GetPlotWhitelistIssueSummaryResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class GetRelatedKeywordsResponse(ZetaModel):
    pass

class GetRenderedLayoutSectionResponse(ZetaModel):
    pass

class GetRoomHighlightResponse(ZetaModel):
    highlight: Optional[Any] = Field(default=None, alias='highlight')

class GetRoomHighlightResponsePlot(ZetaModel):
    pass

class GetRoomHighlightResponseRoomHighlight(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')
    last_message: Optional[Any] = Field(default=None, alias='lastMessage')

class GetRoomHighlightResponseRoomHighlightType(ZetaModel):
    pass

class GetRoomIdResponse(ZetaModel):
    pass

class GetSavedRoomStatusResponse(ZetaModel):
    pass

class GetUserIdResponse(ZetaModel):
    pass

class GetVoicePriceRangesResponse(ZetaModel):
    pass

class GetVoiceSettingRangesResponse(ZetaModel):
    pass

class GoogleSigninButton(ZetaModel):
    pass

class Group(ZetaModel):
    pass

class H(ZetaModel):
    pass

class HERMES_CHUNK_THREAD_ID(ZetaModel):
    pass

class HIGHLIGHT_CARD_THUMBNAIL_HEIGHT(ZetaModel):
    pass

class HIGHLIGHT_CARD_THUMBNAIL_WIDTH(ZetaModel):
    pass

class HOME_FIRST_SCREEN_IMAGE_MAX_WAIT_MS(ZetaModel):
    pass

class HTMLCollection_public(ZetaModel):
    pass

class HalloweenPluginSkinApiDto(ZetaModel):
    pass

class HasOwnProperty(ZetaModel):
    pass

class HeaderContent(ZetaModel):
    pass

class HeaderContentApiDto(ZetaModel):
    pass

class HomeRefreshTimestamp(ZetaModel):
    pass

class HomeSpecialCurationBannerApiDto(ZetaModel):
    navigation: Optional[Any] = Field(default=None, alias='navigation')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class HomeSpecialCurationResponse(ZetaModel):
    banners: Optional[Any] = Field(default=None, alias='banners')

class HomeTabClicked(ZetaModel):
    pass

class HourFromTime(ZetaModel):
    pass

class HoverGesture(ZetaModel):
    change_x: Optional[Any] = Field(default=None, alias='changeX')
    change_y: Optional[Any] = Field(default=None, alias='changeY')

class IDDPrefix(ZetaModel):
    pass

class IMAGE_PICKER_LOCK_SAFETY_MS(ZetaModel):
    pass

class IMPRESSION_LEVEL_AD_REVENUE(ZetaModel):
    pass

class INSTALL_APP(ZetaModel):
    pass

class INTERNAL_DISPATCH_METHOD_KEY(ZetaModel):
    pass

class INTERNAL_getSegmentSpan(ZetaModel):
    span_id: Optional[Any] = Field(default=None, alias='span_id')
    trace_id: Optional[Any] = Field(default=None, alias='trace_id')
    sampled: Optional[Any] = Field(default=None, alias='sampled')
    attributes: Optional[Any] = Field(default=None, alias='attributes')

class INVALID_VALUE(ZetaModel):
    pass

class IN_APP_AD_CLICK(ZetaModel):
    pass

class IN_APP_AD_IMPR(ZetaModel):
    pass

class IOS_PAYMENT_DISABLED(ZetaModel):
    pass

class IS_ANDROID(ZetaModel):
    pass

class IS_IOS(ZetaModel):
    pass

class IS_JEST(ZetaModel):
    pass

class IS_WEB(ZetaModel):
    pass

class IS_WINDOWS(ZetaModel):
    pass

class IS_WINDOW_AVAILABLE(ZetaModel):
    pass

class ImageApiDto(ZetaModel):
    pass

class ImageUploadGuideConfirmedDate(ZetaModel):
    pass

class ImpersonateRequest(ZetaModel):
    pass

class ImpersonateResponse(ZetaModel):
    pass

class InLeapYear(ZetaModel):
    pass

class InProgress(ZetaModel):
    pass

class InfinitePlotsResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class InfinitePlotsTabsResponse(ZetaModel):
    tabs: Optional[Any] = Field(default=None, alias='tabs')

class InfoBoxDateFormat(ZetaModel):
    pass

class InfoBoxInitialValues(ZetaModel):
    scenes: Optional[Any] = Field(default=None, alias='scenes')
    characters: Optional[Any] = Field(default=None, alias='characters')

class InfoBoxSetting(ZetaModel):
    pass

class InitializeNumberFormat(ZetaModel):
    pass

class IntegratedCoinDepositRequest(ZetaModel):
    expire_at: Optional[Any] = Field(default=None, alias='expireAt')
    usage: Optional[Any] = Field(default=None, alias='usage')

class IntegratedCoinDepositRequestUsage(ZetaModel):
    pass

class IntegratedCoinDepositResponse(ZetaModel):
    completed_at: Optional[Any] = Field(default=None, alias='completedAt')

class IntegratedPurchaseCoinProductRequest(ZetaModel):
    usage: Optional[Any] = Field(default=None, alias='usage')

class IntegratedPurchaseCoinProductRequestUsage(ZetaModel):
    pass

class IntegratedPurchaseCoinProductRequestWithdrawalEffort(ZetaModel):
    pass

class IntegratedPurchaseCoinProductResponse(ZetaModel):
    auto_charge: Optional[Any] = Field(default=None, alias='autoCharge')

class IntegratedRefundCoinProductResponse(ZetaModel):
    completed_at: Optional[Any] = Field(default=None, alias='completedAt')

class InteractionCountDesc(ZetaModel):
    pass

class InterstitialAdRequiredTime(ZetaModel):
    pass

class IntroImageToolTipShown(ZetaModel):
    pass

class IosAgeRangeDeclaration(ZetaModel):
    pass

class IosAgeRangeStatus(ZetaModel):
    pass

class IosParentalControl(ZetaModel):
    pass

class IosRegulatoryFeature(ZetaModel):
    pass

class IsNewSignupUser(ZetaModel):
    pass

class IsPlotScrappedResponse(ZetaModel):
    pass

class IssueTokenRequest(ZetaModel):
    pass

class IssueTokenRequestAnonymous(ZetaModel):
    pass

class IssueTokenRequestExternal(ZetaModel):
    external_token: Optional[Any] = Field(default=None, alias='externalToken')

class IssueTokenRequestInternal(ZetaModel):
    pass

class IssueTokenRequestOneTimeCode(ZetaModel):
    pass

class IssueTokenRequestRefresh(ZetaModel):
    pass

class IssueTokenRequestSecretCode(ZetaModel):
    pass

class ItemLayout(ZetaModel):
    accessibility_elements_hidden: Optional[Any] = Field(default=None, alias='accessibilityElementsHidden')
    accessible: Optional[Any] = Field(default=None, alias='accessible')
    important_for_accessibility: Optional[Any] = Field(default=None, alias='importantForAccessibility')
    style: Optional[Any] = Field(default=None, alias='style')
    test_id: Optional[Any] = Field(default=None, alias='testID')
    children: Optional[Any] = Field(default=None, alias='children')

class JOIN_GROUP(ZetaModel):
    pass

class JPEG(ZetaModel):
    pass

class JSResponderContext(ZetaModel):
    pass

class JS_STALL_PROBE_ENABLED(ZetaModel):
    pass

class JpInviteEventRankingEntry(ZetaModel):
    pass

class JpInviteEventRankingResponse(ZetaModel):
    ranking: Optional[Any] = Field(default=None, alias='ranking')

class JpInviteEventRecentEntry(ZetaModel):
    pass

class JpInviteEventStatsResponse(ZetaModel):
    recent: Optional[Any] = Field(default=None, alias='recent')

class JpInviteEventSubmitRequest(ZetaModel):
    pass

class JpInviteEventSubmitResponse(ZetaModel):
    pass

class JsonNode(ZetaModel):
    pass

class KEYBOARD_BORDER_RADIUS(ZetaModel):
    pass

class KEYBOARD_HAS_ROUNDED_CORNERS(ZetaModel):
    pass

class KEYWORDS_MAX_COUNT(ZetaModel):
    pass

class KEYWORD_MAX_LENGTH(ZetaModel):
    pass

class KEYWORD_SEPARATOR_REGEX(ZetaModel):
    pass

class KeyboardContext(ZetaModel):
    progress: Optional[Any] = Field(default=None, alias='progress')
    height: Optional[Any] = Field(default=None, alias='height')

class Keyframe(ZetaModel):
    pass

class KojiDiscountTooltipShown(ZetaModel):
    pass

class L(ZetaModel):
    pass

class LANDING_WINDOW_MS(ZetaModel):
    pass

class LAUNCH_APP(ZetaModel):
    pass

class LEFT(ZetaModel):
    pass

class LOADING(ZetaModel):
    pass

class LOAN_APPLICATION(ZetaModel):
    pass

class LOAN_APPROVAL(ZetaModel):
    pass

class LOAN_DISBURSAL(ZetaModel):
    pass

class LOGIN(ZetaModel):
    pass

class LOW_END_NATIVE_READ_TIMEOUT_MS(ZetaModel):
    pass

class LabsBlocksResponse(ZetaModel):
    pass

class LabsLastVisitedAt(ZetaModel):
    pass

class LabsPlotModerationDecision(ZetaModel):
    pass

class Language(ZetaModel):
    pass

class LastConsecutiveTurnsAllowPushNudgeDate(ZetaModel):
    pass

class LastDiscoverViewedAt(ZetaModel):
    pass

class LastInAppReviewRequestDate(ZetaModel):
    pass

class LastInterstitialVersion(ZetaModel):
    pass

class LastLoginMethod(ZetaModel):
    pass

class LastMessageApiDto(ZetaModel):
    sender: Optional[Any] = Field(default=None, alias='sender')
    contents: Optional[Any] = Field(default=None, alias='contents')
    message_time: Optional[Any] = Field(default=None, alias='messageTime')

class LastNotificationViewedAt(ZetaModel):
    pass

class LastPassExpiredAt(ZetaModel):
    pass

class LastPassType(ZetaModel):
    pass

class LastProDuration(ZetaModel):
    pass

class LastSeenInviteeCount(ZetaModel):
    pass

class LastSlowChatNudgeTime(ZetaModel):
    pass

class LatestCreatorCommentResponse(ZetaModel):
    latest_comment_at: Optional[Any] = Field(default=None, alias='latestCommentAt')

class LatestCreatorReactionAtResponse(ZetaModel):
    latest_reaction_at: Optional[Any] = Field(default=None, alias='latestReactionAt')

class LayoutPlotApiDto(ZetaModel):
    contest_category: Optional[Any] = Field(default=None, alias='contestCategory')
    characters: Optional[Any] = Field(default=None, alias='characters')
    creator: Optional[Any] = Field(default=None, alias='creator')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    released_at: Optional[Any] = Field(default=None, alias='releasedAt')

class LayoutPlotCharacterApiDto(ZetaModel):
    pass

class LineButton(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class Linear(ZetaModel):
    pass

class ListAllPlotCharacterImageResponse(ZetaModel):
    pass

class ListAnnouncementResponse(ZetaModel):
    announcements: Optional[Any] = Field(default=None, alias='announcements')

class ListAutoPaymentSettingsResponse(ZetaModel):
    settings: Optional[Any] = Field(default=None, alias='settings')

class ListBannerResponse(ZetaModel):
    banners: Optional[Any] = Field(default=None, alias='banners')

class ListBlockedHashtagResponse(ZetaModel):
    pass

class ListBlockedPlotResponse(ZetaModel):
    blocked_plots: Optional[Any] = Field(default=None, alias='blockedPlots')

class ListBlockedUserResponse(ZetaModel):
    blocked_users: Optional[Any] = Field(default=None, alias='blockedUsers')

class ListCandidateResponse(ZetaModel):
    candidates: Optional[Any] = Field(default=None, alias='candidates')

class ListCharacterFacialSetResponse(ZetaModel):
    sets: Optional[Any] = Field(default=None, alias='sets')

class ListCharacterSkinResponse(ZetaModel):
    skins: Optional[Any] = Field(default=None, alias='skins')

class ListChatMessageReportCategoryResponse(ZetaModel):
    categories: Optional[Any] = Field(default=None, alias='categories')

class ListChatModelConfigResponse(ZetaModel):
    model_configs: Optional[Any] = Field(default=None, alias='modelConfigs')

class ListCoinExpirationResponse(ZetaModel):
    expirations: Optional[Any] = Field(default=None, alias='expirations')

class ListCoinProductsResponse(ZetaModel):
    products: Optional[Any] = Field(default=None, alias='products')

class ListCoinTransactionResponse(ZetaModel):
    transactions: Optional[Any] = Field(default=None, alias='transactions')

class ListCommentActivityResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListContactAttachmentResponse(ZetaModel):
    contact_attachments: Optional[Any] = Field(default=None, alias='contactAttachments')

class ListContactReplyResponse(ZetaModel):
    contact_replies: Optional[Any] = Field(default=None, alias='contactReplies')

class ListContactResponse(ZetaModel):
    contacts: Optional[Any] = Field(default=None, alias='contacts')

class ListContestWinnerResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ListCreatorReactionResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListCreatorSearchResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListDevServerResponse(ZetaModel):
    dev_servers: Optional[Any] = Field(default=None, alias='devServers')

class ListFaqResponse(ZetaModel):
    faqs: Optional[Any] = Field(default=None, alias='faqs')

class ListFaqSummaryResponse(ZetaModel):
    faqs: Optional[Any] = Field(default=None, alias='faqs')

class ListFeedCurationsResponse(ZetaModel):
    layout_updated_at: Optional[Any] = Field(default=None, alias='layoutUpdatedAt')
    sections: Optional[Any] = Field(default=None, alias='sections')

class ListFeedPostCommentResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')
    comment_blocked_until: Optional[Any] = Field(default=None, alias='commentBlockedUntil')

class ListFeedPostPollVoterResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListFeedPostResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListFollowerResponse(ZetaModel):
    creators: Optional[Any] = Field(default=None, alias='creators')

class ListFollowingCreatorResponse(ZetaModel):
    creators: Optional[Any] = Field(default=None, alias='creators')

class ListFrame4cutResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListFrame4cutWallPostResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListLabsPlotEventBadgesResponse(ZetaModel):
    pass

class ListLikedPlotResponseV2(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListLorebooksForCreatorResponse(ZetaModel):
    lorebooks: Optional[Any] = Field(default=None, alias='lorebooks')

class ListLorebooksResponse(ZetaModel):
    lorebooks: Optional[Any] = Field(default=None, alias='lorebooks')

class ListMessageBookmarksResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListMessageResponse(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class ListMyAccountBlocksResponse(ZetaModel):
    blocks: Optional[Any] = Field(default=None, alias='blocks')

class ListMyFeedPostDraftResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListMyFeedPostResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListMyLorebookPlotsResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ListMyPlotExposureLabelsResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListNotificationsResponse(ZetaModel):
    notifications: Optional[Any] = Field(default=None, alias='notifications')

class ListOnboardingPlotResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ListOshikoreRankingsResponse(ZetaModel):
    rankings: Optional[Any] = Field(default=None, alias='rankings')

class ListPlotCharacterImageResponse(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class ListPlotCommentActivityResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListPlotCoverImageForPreviewResponse(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class ListPlotCoverImageResponse(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class ListPlotLikeUsersResponseV2(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListPlotRankingResponse(ZetaModel):
    rankings: Optional[Any] = Field(default=None, alias='rankings')

class ListPlotRecommendedKeywordResponse(ZetaModel):
    pass

class ListPlotResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ListPlotSearchAutoCompleteResponse(ZetaModel):
    hashtags: Optional[Any] = Field(default=None, alias='hashtags')

class ListPlotSearchAutoCompleteResponseHashtag(ZetaModel):
    pass

class ListPlotSnapshotImageResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListPlotTopicRankingResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ListPlotTopicResponse(ZetaModel):
    topics: Optional[Any] = Field(default=None, alias='topics')

class ListPlotWhitelistIssuesResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListPluginGuideResponse(ZetaModel):
    guides: Optional[Any] = Field(default=None, alias='guides')

class ListPluginIconResponse(ZetaModel):
    icons: Optional[Any] = Field(default=None, alias='icons')

class ListPluginResponse(ZetaModel):
    plugins: Optional[Any] = Field(default=None, alias='plugins')

class ListPolicyResponse(ZetaModel):
    policies: Optional[Any] = Field(default=None, alias='policies')

class ListPopupResponse(ZetaModel):
    popups: Optional[Any] = Field(default=None, alias='popups')

class ListProductsResponse(ZetaModel):
    products: Optional[Any] = Field(default=None, alias='products')

class ListRefundablePaymentsResponse(ZetaModel):
    payments: Optional[Any] = Field(default=None, alias='payments')

class ListRoomFacialImageResponse(ZetaModel):
    facial_images: Optional[Any] = Field(default=None, alias='facialImages')

class ListRoomResponseRoomListItem(ZetaModel):
    last_message: Optional[Any] = Field(default=None, alias='lastMessage')
    plot: Optional[Any] = Field(default=None, alias='plot')

class ListRoomResponseRoomListItemRoomListItemPlot(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class ListRoomResponseV2Content(ZetaModel):
    pass

class ListRoomResponseV2ImageContent(ZetaModel):
    pass

class ListRoomResponseV2InfoBoxCharacter(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListRoomResponseV2InfoBoxContent(ZetaModel):
    scenes: Optional[Any] = Field(default=None, alias='scenes')
    characters: Optional[Any] = Field(default=None, alias='characters')

class ListRoomResponseV2InfoBoxItem(ZetaModel):
    pass

class ListRoomResponseV2LastMessage(ZetaModel):
    contents: Optional[Any] = Field(default=None, alias='contents')

class ListRoomResponseV2RoomListItem(ZetaModel):
    last_message: Optional[Any] = Field(default=None, alias='lastMessage')
    plot: Optional[Any] = Field(default=None, alias='plot')
    pinned_at: Optional[Any] = Field(default=None, alias='pinnedAt')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class ListRoomResponseV2TextContent(ZetaModel):
    pass

class ListRoomsResponse(ZetaModel):
    rooms: Optional[Any] = Field(default=None, alias='rooms')

class ListRoomsResponseV2(ZetaModel):
    rooms: Optional[Any] = Field(default=None, alias='rooms')

class ListSavedRoomsResponse(ZetaModel):
    rooms: Optional[Any] = Field(default=None, alias='rooms')

class ListSavedRoomsResponseSavedRoomListItem(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    last_message: Optional[Any] = Field(default=None, alias='lastMessage')
    plot: Optional[Any] = Field(default=None, alias='plot')

class ListSavedRoomsResponseSavedRoomListItemSavedRoomListItemPlot(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class ListSimilarPlotsResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ListSupportAnnouncementsResponse(ZetaModel):
    support_announcements: Optional[Any] = Field(default=None, alias='supportAnnouncements')

class ListSupportCategoryResponse(ZetaModel):
    support_categories: Optional[Any] = Field(default=None, alias='supportCategories')

class ListUsageVoucherResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ListUserBadgeResponse(ZetaModel):
    badges: Optional[Any] = Field(default=None, alias='badges')

class ListUserExternalRelationResponse(ZetaModel):
    user_external_relations: Optional[Any] = Field(default=None, alias='userExternalRelations')

class ListVoiceTemplatesResponse(ZetaModel):
    templates: Optional[Any] = Field(default=None, alias='templates')

class ListWebRefundRequestsResponse(ZetaModel):
    requests: Optional[Any] = Field(default=None, alias='requests')

class LoadSavedRoomRequest(ZetaModel):
    pass

class LorebookApiDto(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    creator: Optional[Any] = Field(default=None, alias='creator')
    stats: Optional[Any] = Field(default=None, alias='stats')

class LorebookAttachedPlotApiDto(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')
    creator: Optional[Any] = Field(default=None, alias='creator')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    released_at: Optional[Any] = Field(default=None, alias='releasedAt')

class LorebookAttachedPlotSummaryApiDto(ZetaModel):
    pass

class LorebookAttachedPlotsResponse(ZetaModel):
    pass

class LorebookCardApiDto(ZetaModel):
    lorebook: Optional[Any] = Field(default=None, alias='lorebook')

class LorebookCheckAbusingRequest(ZetaModel):
    pass

class LorebookCheckAbusingRequestLorebook(ZetaModel):
    pass

class LorebookCheckAbusingRequestLorebookItem(ZetaModel):
    pass

class LorebookCheckAbusingResponseLorebook(ZetaModel):
    pass

class LorebookCheckAbusingResponseLorebookItem(ZetaModel):
    pass

class LorebookCreatorApiDto(ZetaModel):
    pass

class LorebookDiscoveryRecentPlayResponse(ZetaModel):
    plot_groups: Optional[Any] = Field(default=None, alias='plotGroups')

class LorebookDiscoveryResponse(ZetaModel):
    lorebooks: Optional[Any] = Field(default=None, alias='lorebooks')

class LorebookItemApiDto(ZetaModel):
    pass

class LorebookPlotOrderByProperty(ZetaModel):
    pass

class LorebookRecentPlayPlotGroupApiDto(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')
    lorebooks: Optional[Any] = Field(default=None, alias='lorebooks')

class LorebookRenameTooltipShown(ZetaModel):
    pass

class LorebookSearchOrder(ZetaModel):
    pass

class LorebookSearchResponse(ZetaModel):
    lorebooks: Optional[Any] = Field(default=None, alias='lorebooks')

class LorebookStatsApiDto(ZetaModel):
    pass

class LorebookStatus(ZetaModel):
    pass

class LucaAwarenessTooltipShownDate(ZetaModel):
    pass

class M(ZetaModel):
    pass

class MARGIN_OF_ERROR_SECONDS(ZetaModel):
    pass

class MAX_DELETE_SELECTION_COUNT(ZetaModel):
    pass

class MAX_IMAGE_BYTES(ZetaModel):
    pass

class MAX_IMAGE_COUNT(ZetaModel):
    pass

class MAX_ITEM_COUNT(ZetaModel):
    pass

class MAX_LOREBOOK_PER_PLOT(ZetaModel):
    pass

class MAX_PENDING_CALLBACK_CALLS(ZetaModel):
    pass

class MAX_PLOT_LINK_COUNT(ZetaModel):
    pass

class MAX_POLL_COUNT(ZetaModel):
    pass

class MAX_POLL_DURATION_MINUTES(ZetaModel):
    pass

class MAX_POLL_OPTION_COUNT(ZetaModel):
    pass

class MAX_POLL_OPTION_LENGTH(ZetaModel):
    pass

class MAX_POLL_QUESTION_LENGTH(ZetaModel):
    pass

class MAX_REPORTS(ZetaModel):
    pass

class MAX_TOTAL_IMAGE_BYTES(ZetaModel):
    pass

class MIDDLE(ZetaModel):
    pass

class MIN_POLL_DURATION_MINUTES(ZetaModel):
    pass

class MIN_POLL_OPTION_COUNT(ZetaModel):
    pass

class MISSING_INTL_API(ZetaModel):
    pass

class MISSING_VALUE(ZetaModel):
    pass

class MaintenanceApiDto(ZetaModel):
    start_at: Optional[Any] = Field(default=None, alias='startAt')
    end_at: Optional[Any] = Field(default=None, alias='endAt')

class ManualGesture(ZetaModel):
    pass

class MaskedView(ZetaModel):
    pass

class MaterializePaint(ZetaModel):
    pass

class MessageApiDto(ZetaModel):
    pass

class MessageApiDtoContentApiDto(ZetaModel):
    pass

class MessageApiDtoCyoaApiDto(ZetaModel):
    choices: Optional[Any] = Field(default=None, alias='choices')

class MessageApiDtoCyoaApiDtoCyoaChoiceApiDto(ZetaModel):
    pass

class MessageApiDtoImageApiDto(ZetaModel):
    pass

class MessageApiDtoInfoBoxApiDto(ZetaModel):
    scenes: Optional[Any] = Field(default=None, alias='scenes')
    characters: Optional[Any] = Field(default=None, alias='characters')

class MessageApiDtoInfoBoxApiDtoCharacterApiDto(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class MessageApiDtoInfoBoxApiDtoItemApiDto(ZetaModel):
    pass

class MessageApiDtoPluginApiDto(ZetaModel):
    data: Optional[Any] = Field(default=None, alias='data')

class MessageApiDtoPluginDecorationApiDto(ZetaModel):
    data: Optional[Any] = Field(default=None, alias='data')

class MessageApiDtoSender(ZetaModel):
    pass

class MessageApiDtoTextApiDto(ZetaModel):
    pass

class MessageApiDtoTopicApiDto(ZetaModel):
    pass

class MessageBookmarkApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class MessageBookmarkCountResponse(ZetaModel):
    pass

class MessageBookmarkUsageResponse(ZetaModel):
    pass

class MessageBookmarkWithMessageApiDto(ZetaModel):
    bookmark: Optional[Any] = Field(default=None, alias='bookmark')
    message: Optional[Any] = Field(default=None, alias='message')

class MessageChunkApiDto(ZetaModel):
    contents: Optional[Any] = Field(default=None, alias='contents')

class MessageChunkApiDtoContentApiDto(ZetaModel):
    pass

class MessageChunkApiDtoCyoaApiDto(ZetaModel):
    choices: Optional[Any] = Field(default=None, alias='choices')

class MessageChunkApiDtoCyoaApiDtoCyoaChoiceApiDto(ZetaModel):
    pass

class MessageChunkApiDtoInfoBoxApiDto(ZetaModel):
    scenes: Optional[Any] = Field(default=None, alias='scenes')
    characters: Optional[Any] = Field(default=None, alias='characters')

class MessageChunkApiDtoInfoBoxApiDtoCharacterApiDto(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class MessageChunkApiDtoInfoBoxApiDtoItemApiDto(ZetaModel):
    pass

class MessageChunkApiDtoPluginApiDto(ZetaModel):
    data: Optional[Any] = Field(default=None, alias='data')

class MessageChunkApiDtoTextApiDto(ZetaModel):
    pass

class MessagePointer(ZetaModel):
    pass

class MessageSnapshotImageApiDto(ZetaModel):
    pass

class MessageSnapshotImageStatus(ZetaModel):
    pass

class MessageVoiceApiDto(ZetaModel):
    pass

class MinFromTime(ZetaModel):
    pass

class Miter(ZetaModel):
    pass

class MonthFromTime(ZetaModel):
    pass

class Mood(ZetaModel):
    pass

class MotionIsMounted(ZetaModel):
    pass

class MozUserSelect(ZetaModel):
    pass

class MultiToken(ZetaModel):
    pass

class MultiValueMapStringPart(ZetaModel):
    pass

class MyFeedPostApiDto(ZetaModel):
    edited_at: Optional[Any] = Field(default=None, alias='editedAt')
    published_at: Optional[Any] = Field(default=None, alias='publishedAt')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class MyFeedPostDraftApiDto(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class MyPlotExposureLabel(ZetaModel):
    pass

class NATIVE(ZetaModel):
    pass

class NAVIGATE_ACK_TIMEOUT_MS(ZetaModel):
    pass

class NativeAdView(ZetaModel):
    children: Optional[Any] = Field(default=None, alias='children')

class Navigate(ZetaModel):
    pass

class Nearest(ZetaModel):
    pass

class NeedToRefreshToken(ZetaModel):
    pass

class NeededToPlayerCharacterDisplayToolTipShown(ZetaModel):
    pass

class NewTopicQuotaPopupShown(ZetaModel):
    pass

class NoPhoneNumber(ZetaModel):
    pass

class NodeList_public(ZetaModel):
    pass

class _None(ZetaModel):
    pass

class NotFound(ZetaModel):
    pass

class NotificationAction(ZetaModel):
    pass

class NotificationActionApiDto(ZetaModel):
    pass

class NotificationActionApiDtoOpenCustomModal(ZetaModel):
    header_content: Optional[Any] = Field(default=None, alias='headerContent')
    content: Optional[Any] = Field(default=None, alias='content')
    footer_content: Optional[Any] = Field(default=None, alias='footerContent')

class NotificationActionApiDtoOpenCustomModalFooterContentApiDtoOpenUrl(ZetaModel):
    pass

class NotificationActionApiDtoOpenCustomModalFooterContentApiDtoText(ZetaModel):
    pass

class NotificationActionApiDtoOpenCustomModalHeaderContentApiDtoText(ZetaModel):
    pass

class NotificationActionApiDtoOpenCustomModalModalSection(ZetaModel):
    content: Optional[Any] = Field(default=None, alias='content')

class NotificationActionApiDtoOpenCustomModalSectionContentApiDtoOpenUrl(ZetaModel):
    pass

class NotificationActionApiDtoOpenCustomModalSectionContentApiDtoReasonGroup(ZetaModel):
    pass

class NotificationActionApiDtoOpenCustomModalSectionContentApiDtoText(ZetaModel):
    pass

class NotificationActionApiDtoOpenModal(ZetaModel):
    pass

class NotificationActionApiDtoOpenScreens(ZetaModel):
    navigates: Optional[Any] = Field(default=None, alias='navigates')

class NotificationActionApiDtoOpenUrl(ZetaModel):
    pass

class NotificationActionOpenCustomModal(ZetaModel):
    header_content: Optional[Any] = Field(default=None, alias='headerContent')
    content: Optional[Any] = Field(default=None, alias='content')
    footer_content: Optional[Any] = Field(default=None, alias='footerContent')

class NotificationActionOpenCustomModalFooterContentOpenUrl(ZetaModel):
    pass

class NotificationActionOpenCustomModalFooterContentText(ZetaModel):
    pass

class NotificationActionOpenCustomModalHeaderContentText(ZetaModel):
    pass

class NotificationActionOpenCustomModalModalSection(ZetaModel):
    content: Optional[Any] = Field(default=None, alias='content')

class NotificationActionOpenCustomModalSectionContentOpenUrl(ZetaModel):
    pass

class NotificationActionOpenCustomModalSectionContentReasonGroup(ZetaModel):
    pass

class NotificationActionOpenCustomModalSectionContentText(ZetaModel):
    pass

class NotificationActionOpenModal(ZetaModel):
    pass

class NotificationActionOpenScreens(ZetaModel):
    navigates: Optional[Any] = Field(default=None, alias='navigates')

class NotificationActionOpenScreensScreenNavigate(ZetaModel):
    pass

class NotificationActionOpenUrl(ZetaModel):
    pass

class NotificationApiDto(ZetaModel):
    pass

class NotificationPopupShown(ZetaModel):
    pass

class NotificationType(ZetaModel):
    pass

class NotifyLabsPlotFirstReleaseRequest(ZetaModel):
    pass

class NotifyLabsPlotLikeRequest(ZetaModel):
    pass

class NotifyLabsPlotModerationRequest(ZetaModel):
    pass

class NudgeType(ZetaModel):
    pass

class NuttyRefundRequest(ZetaModel):
    pass

class NuttyUserApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    migration_finished_at: Optional[Any] = Field(default=None, alias='migrationFinishedAt')

class ORDER_ID(ZetaModel):
    pass

class OnShakeEventName(ZetaModel):
    pass

class OnboardingPlotApiDto(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')
    missions: Optional[Any] = Field(default=None, alias='missions')

class OnboardingPlotMissionApiDto(ZetaModel):
    pass

class OnboardingSceneApiDto(ZetaModel):
    bubbles: Optional[Any] = Field(default=None, alias='bubbles')

class OnboardingSceneBubbleApiDto(ZetaModel):
    pass

class OnboardingSceneSenderType(ZetaModel):
    pass

class OneDayPassRefundEligibilityResponse(ZetaModel):
    refund_deadline: Optional[Any] = Field(default=None, alias='refundDeadline')
    usage_status: Optional[Any] = Field(default=None, alias='usageStatus')

class OneDayPassRefundResultResponse(ZetaModel):
    refunded_at: Optional[Any] = Field(default=None, alias='refundedAt')

class OneDayPassUsageStatusResponse(ZetaModel):
    pass

class OpenApiChatResponse(ZetaModel):
    pass

class OpenStoreProductApiDto(ZetaModel):
    next_billing_date: Optional[Any] = Field(default=None, alias='nextBillingDate')

class OpenStoreProductApiType(ZetaModel):
    pass

class OpenStoreType(ZetaModel):
    pass

class OptionApiDto(ZetaModel):
    contents: Optional[Any] = Field(default=None, alias='contents')

class Options(ZetaModel):
    pass

class OptionsTurnCount(ZetaModel):
    pass

class OrderByDirection(ZetaModel):
    pass

class OrdinaryHasInstance(ZetaModel):
    pass

class OriginalProModalShown(ZetaModel):
    pass

class OshikoreCandidateResponse(ZetaModel):
    character: Optional[Any] = Field(default=None, alias='character')

class OshikoreCaughtApiDto(ZetaModel):
    pass

class OshikoreCharacterApiDto(ZetaModel):
    pass

class OshikoreRankingResponse(ZetaModel):
    pass

class OshikoreReportResponse(ZetaModel):
    pass

class OshikoreResultResponse(ZetaModel):
    caught: Optional[Any] = Field(default=None, alias='caught')

class OshikoreSessionResponse(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')

class PAINT_BACKSTOP_TIMEOUT_MS(ZetaModel):
    pass

class PART_TYPE(ZetaModel):
    pass

class PASS_PURCHASE_INVALIDATE_APIS(ZetaModel):
    pass

class PATTERN_CHARS(ZetaModel):
    pass

class PNG(ZetaModel):
    pass

class POLICY_MARKDOWN_ALLOWED_ELEMENTS(ZetaModel):
    pass

class POLICY_MARKDOWN_REHYPE_PLUGINS(ZetaModel):
    pass

class POLICY_MARKDOWN_REMARK_PLUGINS(ZetaModel):
    pass

class PREVIOUS_TRACE_KEY(ZetaModel):
    pass

class PREVIOUS_TRACE_MAX_DURATION(ZetaModel):
    pass

class PREVIOUS_TRACE_TMP_SPAN_ATTRIBUTE(ZetaModel):
    pass

class PRICE(ZetaModel):
    pass

class PRODUCTS_FETCH_COALESCE_WINDOW_MS(ZetaModel):
    pass

class PROGRESS_ANIMATION(ZetaModel):
    pass

class PULL_DOWN_CLOSE_THRESHOLD(ZetaModel):
    pass

class PURCHASE(ZetaModel):
    pass

class Pacing(ZetaModel):
    pass

class PageCreatorCommentResponse(ZetaModel):
    comments: Optional[Any] = Field(default=None, alias='comments')

class PageLorebookAttachedPlotResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class PagePlotCommentResponse(ZetaModel):
    comments: Optional[Any] = Field(default=None, alias='comments')

class PagePlotForCreatorResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class PagePlotResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class PagePlotScrappedResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class PagePlotSearchResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class PagePlotSearchV2Response(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class PaidModelNewPlotTooltipShownDate(ZetaModel):
    pass

class PanGesture(ZetaModel):
    pass

class Parser(ZetaModel):
    pass

class PartitionNumberRangePattern(ZetaModel):
    get_internal_slots: Optional[Any] = Field(default=None, alias='getInternalSlots')

class PassNudgeOneShownDate(ZetaModel):
    pass

class PassNudgeShown(ZetaModel):
    pass

class PassNudgeTwoShownDate(ZetaModel):
    pass

class PatchAutoPaymentSettingRequest(ZetaModel):
    pass

class PatchAutoPaymentSettingRequestSchedule(ZetaModel):
    pass

class PatchAutoPaymentSettingRequestThreshold(ZetaModel):
    pass

class PatchCharacterFacialSettingRequest(ZetaModel):
    pass

class PatchPlotDraftRequest(ZetaModel):
    pass

class PatchUserCharacterVoiceSettingRequest(ZetaModel):
    pass

class PatchUserChatProfileRequest(ZetaModel):
    pass

class PatchUserPlotChatProfileRequest(ZetaModel):
    pass

class PatchUserProfileRequest(ZetaModel):
    pass

class PaymentInfoApiDto(ZetaModel):
    pass

class PaymentInfoApiDtoCodaPay(ZetaModel):
    pass

class PaymentInfoApiDtoTossPayments(ZetaModel):
    payment_method_detail: Optional[Any] = Field(default=None, alias='paymentMethodDetail')

class PaymentMethod(ZetaModel):
    card: Optional[Any] = Field(default=None, alias='card')

class PaymentMethodDetailApiDto(ZetaModel):
    pass

class PaymentMethodDetailApiDtoCard(ZetaModel):
    pass

class PaymentMethodDetailApiDtoEasyPay(ZetaModel):
    pass

class PaymentMethodDetailApiDtoTransfer(ZetaModel):
    pass

class PaymentMethodType(ZetaModel):
    pass

class PendingDeepLink(ZetaModel):
    pass

class PendingDestination(ZetaModel):
    pass

class PendingSignupAfterATT(ZetaModel):
    pass

class PerformanceObserver(ZetaModel):
    pass

class PerformanceObserverEntryList(ZetaModel):
    pass

class PerformanceObserverEntryList_public(ZetaModel):
    pass

class Performance_public(ZetaModel):
    pass

class PinCommentRequest(ZetaModel):
    pass

class PinFeedPostRequest(ZetaModel):
    pass

class PinchGesture(ZetaModel):
    scale_change: Optional[Any] = Field(default=None, alias='scaleChange')

class PlayStorePubSubMessage(ZetaModel):
    pass

class PlayStorePubSubPushRequest(ZetaModel):
    message: Optional[Any] = Field(default=None, alias='message')

class PlotAboutApiDto(ZetaModel):
    contents: Optional[Any] = Field(default=None, alias='contents')
    characters: Optional[Any] = Field(default=None, alias='characters')

class PlotAboutCharacterApiDto(ZetaModel):
    pass

class PlotAboutContentApiDto(ZetaModel):
    pass

class PlotAboutContentApiDtoImage(ZetaModel):
    pass

class PlotAboutContentApiDtoText(ZetaModel):
    pass

class PlotAboutDraftApiDto(ZetaModel):
    contents: Optional[Any] = Field(default=None, alias='contents')
    characters: Optional[Any] = Field(default=None, alias='characters')

class PlotApiDto(ZetaModel):
    pass

class PlotCharacterApiDto(ZetaModel):
    pass

class PlotCharacterDraftApiDto(ZetaModel):
    pass

class PlotChatProfileApiDto(ZetaModel):
    pass

class PlotChatProfileDraftApiDto(ZetaModel):
    pass

class PlotChatProfileForRoomApiDtoPlotChatProfileContent(ZetaModel):
    pass

class PlotChatProfileForRoomApiDtoUserChatProfileId(ZetaModel):
    pass

class PlotCommentActivityApiDto(ZetaModel):
    pass

class PlotCommentActivityComment(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    snapshot: Optional[Any] = Field(default=None, alias='snapshot')
    frame4cut: Optional[Any] = Field(default=None, alias='frame4cut')

class PlotCommentActivityLike(ZetaModel):
    comment_author: Optional[Any] = Field(default=None, alias='commentAuthor')
    plot: Optional[Any] = Field(default=None, alias='plot')
    liked_at: Optional[Any] = Field(default=None, alias='likedAt')

class PlotCommentActivityPlot(ZetaModel):
    pass

class PlotCommentActivityReply(ZetaModel):
    parent_comment: Optional[Any] = Field(default=None, alias='parentComment')
    plot: Optional[Any] = Field(default=None, alias='plot')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    snapshot: Optional[Any] = Field(default=None, alias='snapshot')
    frame4cut: Optional[Any] = Field(default=None, alias='frame4cut')

class PlotCommentActivityUser(ZetaModel):
    pass

class PlotCommentApiDto(ZetaModel):
    author: Optional[Any] = Field(default=None, alias='author')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    edited_at: Optional[Any] = Field(default=None, alias='editedAt')
    snapshot: Optional[Any] = Field(default=None, alias='snapshot')
    frame4cut: Optional[Any] = Field(default=None, alias='frame4cut')
    replies: Optional[Any] = Field(default=None, alias='replies')

class PlotCommentAuthorApiDto(ZetaModel):
    badge: Optional[Any] = Field(default=None, alias='badge')

class PlotCommentCountResponse(ZetaModel):
    last_commented_at: Optional[Any] = Field(default=None, alias='lastCommentedAt')
    blocked_until: Optional[Any] = Field(default=None, alias='blockedUntil')

class PlotCommentSettingResponse(ZetaModel):
    pass

class PlotCommentSort(ZetaModel):
    pass

class PlotCommentWindowStatus(ZetaModel):
    pass

class PlotContestBadgeApiDto(ZetaModel):
    pass

class PlotContestForCreatorApiDto(ZetaModel):
    pass

class PlotCreatorApiDto(ZetaModel):
    badge: Optional[Any] = Field(default=None, alias='badge')

class PlotCreatorForCreatorApiDto(ZetaModel):
    pass

class PlotDraftApiDto(ZetaModel):
    pass

class PlotFeature(ZetaModel):
    pass

class PlotFirstImpressionSurvey(ZetaModel):
    pass

class PlotFirstImpressionSurveyExposureRequest(ZetaModel):
    pass

class PlotFirstImpressionSurveyReason(ZetaModel):
    pass

class PlotFirstImpressionSurveyResponseRequest(ZetaModel):
    pass

class PlotFirstImpressionSurveyVisitRequest(ZetaModel):
    pass

class PlotFirstImpressionSurveyVisitResponse(ZetaModel):
    pass

class PlotForCreatorApiDto(ZetaModel):
    pass

class PlotForQuizApiDto(ZetaModel):
    pass

class PlotForResurrectedApiDto(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')

class PlotForResurrectedListResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class PlotImageApiDtoWithAspectRatio(ZetaModel):
    pass

class PlotImageUploadResult(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class PlotImageUploadResultFailed(ZetaModel):
    pass

class PlotImageUploadResultSuccess(ZetaModel):
    pass

class PlotIntroApiDto(ZetaModel):
    conversation: Optional[Any] = Field(default=None, alias='conversation')

class PlotIntroDraftApiDto(ZetaModel):
    conversation: Optional[Any] = Field(default=None, alias='conversation')

class PlotLanguageEditionApiDto(ZetaModel):
    pass

class PlotLanguageEditionsApiDto(ZetaModel):
    editions: Optional[Any] = Field(default=None, alias='editions')

class PlotLikeAudienceRequest(ZetaModel):
    pass

class PlotLikeAudienceResponse(ZetaModel):
    users: Optional[Any] = Field(default=None, alias='users')

class PlotLikeAudienceUser(ZetaModel):
    pass

class PlotLikeRelation(ZetaModel):
    pass

class PlotLikeSummaryResponseV2(ZetaModel):
    pass

class PlotLikeUserApiDtoV2(ZetaModel):
    pass

class PlotMode(ZetaModel):
    pass

class PlotOrderByProperty(ZetaModel):
    pass

class PlotPluginConfigurationApiDto(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')
    draft_value: Optional[Any] = Field(default=None, alias='draftValue')
    constraints: Optional[Any] = Field(default=None, alias='constraints')

class PlotPluginConfigurationsResponse(ZetaModel):
    plugins: Optional[Any] = Field(default=None, alias='plugins')

class PlotPluginDeclarationApiDto(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')

class PlotProfileImageGenerateJobRequest(ZetaModel):
    pass

class PlotProfileImagePromptTranslationRequest(ZetaModel):
    pass

class PlotProfileImageStyleResponse(ZetaModel):
    pass

class PlotRankingApiDto(ZetaModel):
    characters: Optional[Any] = Field(default=None, alias='characters')
    intros: Optional[Any] = Field(default=None, alias='intros')
    creator: Optional[Any] = Field(default=None, alias='creator')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    contest_category: Optional[Any] = Field(default=None, alias='contestCategory')

class PlotReleaseNudgeApiDto(ZetaModel):
    nudge: Optional[Any] = Field(default=None, alias='nudge')

class PlotReleaseNudgeLandingType(ZetaModel):
    pass

class PlotReleaseNudgeTargetApiDto(ZetaModel):
    pass

class PlotScope(ZetaModel):
    pass

class PlotScopeAnyPlot(ZetaModel):
    pass

class PlotScopeOwnPlots(ZetaModel):
    pass

class PlotScopePlots(ZetaModel):
    pass

class PlotSearchItemApiDto(ZetaModel):
    pass

class PlotSearchItemLabs(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')

class PlotSearchItemZeta(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')

class PlotSearchOrder(ZetaModel):
    pass

class PlotSearchRecommendedPlaceholderResponse(ZetaModel):
    pass

class PlotSearchSource(ZetaModel):
    pass

class PlotShowcaseListApiResponse(ZetaModel):
    showcases: Optional[Any] = Field(default=None, alias='showcases')

class PlotSnapshotImageApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class PlotStatus(ZetaModel):
    pass

class PlotSummaryApiDto(ZetaModel):
    pass

class PlotTopicApiDto(ZetaModel):
    pass

class PlotUnlimitedDisabledReason(ZetaModel):
    pass

class PlotUnlimitedMonitoringStatus(ZetaModel):
    pass

class PlotWhitelistIssue(ZetaModel):
    reasons: Optional[Any] = Field(default=None, alias='reasons')

class PlotWhitelistIssueCategory(ZetaModel):
    pass

class PlotWhitelistIssuePlot(ZetaModel):
    pass

class PlotWhitelistIssueReason(ZetaModel):
    pass

class PlotWhitelistIssueStatus(ZetaModel):
    pass

class PlotWithSnapshotApiDto(ZetaModel):
    creator: Optional[Any] = Field(default=None, alias='creator')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    released_at: Optional[Any] = Field(default=None, alias='releasedAt')

class PluginApiDto(ZetaModel):
    pass

class PluginChipApiDto(ZetaModel):
    pass

class PluginChipKind(ZetaModel):
    pass

class PluginEventCreatedResponse(ZetaModel):
    pass

class PluginEventStreamApiDto(ZetaModel):
    pass

class PluginEventStreamChunk(ZetaModel):
    pass

class PluginEventStreamDone(ZetaModel):
    pass

class PluginGuideApiDto(ZetaModel):
    pass

class PluginIconApiDto(ZetaModel):
    chips: Optional[Any] = Field(default=None, alias='chips')

class PluginManifestApiDto(ZetaModel):
    manifest: Optional[Any] = Field(default=None, alias='manifest')

class PluginSelection(ZetaModel):
    pass

class PluginSelectionAll(ZetaModel):
    pass

class PluginSelectionIn(ZetaModel):
    pass

class PluginSelectionNotIn(ZetaModel):
    pass

class PluginUsagePlotApiDto(ZetaModel):
    creator: Optional[Any] = Field(default=None, alias='creator')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')
    released_at: Optional[Any] = Field(default=None, alias='releasedAt')

class PointOfView(ZetaModel):
    pass

class PolicyApiDto(ZetaModel):
    pass

class PolicySummaryApiDto(ZetaModel):
    pass

class PolicyType(ZetaModel):
    pass

class PopupApiDto(ZetaModel):
    click_action: Optional[Any] = Field(default=None, alias='clickAction')

class PreferredGenresRepresentativePlotsResponse(ZetaModel):
    genres: Optional[Any] = Field(default=None, alias='genres')

class PriceChangeNudgeProductApiDto(ZetaModel):
    pass

class PriceChangeNudgeResponse(ZetaModel):
    products: Optional[Any] = Field(default=None, alias='products')

class PrimaryButton(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class ProBenefitProperty(ZetaModel):
    pass

class ProPurchaseModal(ZetaModel):
    pass

class ProductType(ZetaModel):
    pass

class PromotionConsentNudgeLastShownDate(ZetaModel):
    pass

class ProviderSpec(ZetaModel):
    pass

class ProviderType(ZetaModel):
    pass

class PurchaseBulkRequest(ZetaModel):
    purchases: Optional[Any] = Field(default=None, alias='purchases')

class PurchaseBulkRequestPurchaseInfo(ZetaModel):
    pass

class PurchaseCoinProductRequest(ZetaModel):
    pass

class PurchaseContext(ZetaModel):
    pass

class PurchaseEvent(ZetaModel):
    pass

class PurchaseFrame4cutVideoRequest(ZetaModel):
    pass

class PurchaseHistoryLength(ZetaModel):
    pass

class PurchaseOrderId(ZetaModel):
    pass

class PurchasePath(ZetaModel):
    pass

class PurchasePieceAmount(ZetaModel):
    pass

class PurchaseProductId(ZetaModel):
    pass

class PurchaseProductType(ZetaModel):
    pass

class PurchaseRedirectPath(ZetaModel):
    pass

class PurchaseRequest(ZetaModel):
    pass

class PurchaseStatus(ZetaModel):
    pass

class PushBlurMaskFilter(ZetaModel):
    pass

class PushColorFilter(ZetaModel):
    pass

class PushImageFilter(ZetaModel):
    pass

class PushMessagePreprocessType(ZetaModel):
    pass

class PushPathEffect(ZetaModel):
    pass

class PushShader(ZetaModel):
    pass

class PushType(ZetaModel):
    pass

class PutCharacterSkinSettingRequest(ZetaModel):
    pass

class PutCharacterVoiceSettingApiDto(ZetaModel):
    pass

class PutCharacterVoiceSettingApiDtoDisable(ZetaModel):
    pass

class PutCharacterVoiceSettingApiDtoEnable(ZetaModel):
    setting: Optional[Any] = Field(default=None, alias='setting')

class PutMessageRequest(ZetaModel):
    pass

class PutMessageResponse(ZetaModel):
    message: Optional[Any] = Field(default=None, alias='message')

class Q(ZetaModel):
    pass

class QUANTITY(ZetaModel):
    pass

class QuickReplyFreeTooltipShown(ZetaModel):
    pass

class QuickReplyFreeTrial(ZetaModel):
    pass

class QuickReplyNudgeStore(ZetaModel):
    pass

class QuickReplyPurchasePopupHidden(ZetaModel):
    pass

class QuickReplySwipeGuideShown(ZetaModel):
    pass

class QuizAgeGroup(ZetaModel):
    pass

class QuizAnswer(ZetaModel):
    pass

class QuizAnswerAnyPlotAnswer(ZetaModel):
    pass

class QuizAnswerSinglePlotAnswer(ZetaModel):
    pass

class QuizCountType(ZetaModel):
    pass

class QuizGender(ZetaModel):
    pass

class QuizPeriodType(ZetaModel):
    pass

class QuizQuestionApiDto(ZetaModel):
    pass

class QuizQuestionApiDtoChatExistBy(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class QuizQuestionApiDtoChatMostBy(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class QuizReward(ZetaModel):
    pass

class QuizRewardNone(ZetaModel):
    pass

class QuizRewardPiece(ZetaModel):
    pass

class QuizSelection(ZetaModel):
    pass

class QuizSelectionSinglePlotSelection(ZetaModel):
    pass

class RATE(ZetaModel):
    pass

class RATE_LIMIT_RETRY_DELAY_MS(ZetaModel):
    pass

class REACT_NATIVE_URL_POLYFILL(ZetaModel):
    pass

class RECOVERY_LOADING_ID(ZetaModel):
    pass

class REGISTRATION(ZetaModel):
    pass

class REPORT_COOLDOWN_MS(ZetaModel):
    pass

class RIGHT(ZetaModel):
    pass

class ROOM_LIST_THUMBNAIL_BORDER_RADIUS(ZetaModel):
    pass

class ROOM_LIST_THUMBNAIL_HEIGHT(ZetaModel):
    pass

class ROOM_LIST_THUMBNAIL_WIDTH(ZetaModel):
    pass

class RPGPlotGuideShownRecord(ZetaModel):
    pass

class RankingFilterType(ZetaModel):
    pass

class RankingGender(ZetaModel):
    pass

class RankingType(ZetaModel):
    pass

class RateChatSnapshotImageRequest(ZetaModel):
    pass

class RateChatSnapshotImageRequestReact(ZetaModel):
    pass

class RateGeneratedCharacterImageRequest(ZetaModel):
    pass

class RateGeneratedCharacterImageRequestReact(ZetaModel):
    pass

class ReactivatePassNudgeBottomSheetShown(ZetaModel):
    pass

class RecentPreReleasePlotResponse(ZetaModel):
    recent_plot: Optional[Any] = Field(default=None, alias='recentPlot')

class RecentSearchKeywords(ZetaModel):
    pass

class RecommendMetadata(ZetaModel):
    pass

class RecommendedCreatorApiDto(ZetaModel):
    representative_plots: Optional[Any] = Field(default=None, alias='representativePlots')

class RecommendedMessageHistoryResponse(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class RecommendedMessageHistoryResponseReply(ZetaModel):
    pass

class RecommendedMessageHistoryResponseReplyHistory(ZetaModel):
    replies: Optional[Any] = Field(default=None, alias='replies')

class RecommendedMessageQuotaResponse(ZetaModel):
    pass

class RecommendedMessageResponse(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class RecommendedMessageResponseMessage(ZetaModel):
    pass

class RecommendedMessageStreamApiDto(ZetaModel):
    contents: Optional[Any] = Field(default=None, alias='contents')
    message_time: Optional[Any] = Field(default=None, alias='messageTime')

class RecommendedMessageStreamApiDtoTextApiDto(ZetaModel):
    pass

class Recorder(ZetaModel):
    type_: Optional[Any] = Field(default=None, alias='type')
    props: Optional[Any] = Field(default=None, alias='props')

class RedeemAdFreeVoucherResponse(ZetaModel):
    active_until: Optional[Any] = Field(default=None, alias='activeUntil')

class RedeemCodeRequest(ZetaModel):
    pass

class RedeemCodeResponse(ZetaModel):
    reward: Optional[Any] = Field(default=None, alias='reward')

class RedeemZetaPassVoucherResponse(ZetaModel):
    expires_at: Optional[Any] = Field(default=None, alias='expiresAt')

class RedemptionCodePreviewResponse(ZetaModel):
    reward: Optional[Any] = Field(default=None, alias='reward')

class RedemptionCodeReward(ZetaModel):
    pass

class RedemptionCodeRewardCoin(ZetaModel):
    pass

class RedemptionCodeRewardSubscriptionPeriod(ZetaModel):
    subscription_expires_at: Optional[Any] = Field(default=None, alias='subscriptionExpiresAt')

class RedemptionCodeType(ZetaModel):
    pass

class RedirectPath(ZetaModel):
    pass

class RedirectUrl(ZetaModel):
    pass

class RefreshToken(ZetaModel):
    pass

class RefundablePaymentApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class RegisterLabsSuccessPlotRequest(ZetaModel):
    pass

class RegisterPlotProfileImageGenerationJobResponse(ZetaModel):
    pass

class RelatedUsersOrderBy(ZetaModel):
    pass

class RenderedLayoutSectionApiDto(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class RenderedLayoutSectionApiDtoBigProfile(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoCreatorRow(ZetaModel):
    creators: Optional[Any] = Field(default=None, alias='creators')

class RenderedLayoutSectionApiDtoDiceRoll(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoDiscoveryRecommendedRefreshView(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoFeedPreviewList(ZetaModel):
    posts: Optional[Any] = Field(default=None, alias='posts')

class RenderedLayoutSectionApiDtoPlotPoolMoreView(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoPlotShowcase(ZetaModel):
    showcase: Optional[Any] = Field(default=None, alias='showcase')

class RenderedLayoutSectionApiDtoPlotWithPluginUsage(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoPlotWithSnapshot(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoRanking(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoRankingEntry(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')

class RenderedLayoutSectionApiDtoRecentlyCreatedWithMoreView(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoRecommendedReply(ZetaModel):
    plot_replies: Optional[Any] = Field(default=None, alias='plotReplies')

class RenderedLayoutSectionApiDtoRecommendedReplyPlotReplies(ZetaModel):
    plot: Optional[Any] = Field(default=None, alias='plot')

class RenderedLayoutSectionApiDtoSmallProfile(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class RenderedLayoutSectionApiDtoTopicSection(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ReorderPlotCharacterImagesRequest(ZetaModel):
    pass

class ReorderPlotCharacterImagesResponse(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class ReorderPlotCoverImagesRequest(ZetaModel):
    pass

class ReorderPlotCoverImagesResponse(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class ReparentHost(ZetaModel):
    pass

class ReparentSlot(ZetaModel):
    pass

class ReplyParentApiDto(ZetaModel):
    pass

class ReportCharacterProfileImageGenerationResultRequest(ZetaModel):
    pass

class ReportCharacterProfileImageGenerationResultRequestType(ZetaModel):
    pass

class ReportChatSnapshotImageRequest(ZetaModel):
    pass

class ReportChatSnapshotImageRequestType(ZetaModel):
    pass

class ReportFeedPostCommentRequest(ZetaModel):
    pass

class ReportFeedPostRequest(ZetaModel):
    pass

class ReportPlotCommentRequest(ZetaModel):
    pass

class ReportPlotCommentResponse(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class ReportType(ZetaModel):
    pass

class RequestAdditionalAuthResponse(ZetaModel):
    pass

class ResponseLength(ZetaModel):
    pass

class RestoreCTM(ZetaModel):
    pass

class RestorePaint(ZetaModel):
    pass

class RestorePaintDeclaration(ZetaModel):
    pass

class RewardAdTriggeredTime(ZetaModel):
    pass

class RoomApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    last_message: Optional[Any] = Field(default=None, alias='lastMessage')
    plot: Optional[Any] = Field(default=None, alias='plot')
    saved_at: Optional[Any] = Field(default=None, alias='savedAt')
    penalty: Optional[Any] = Field(default=None, alias='penalty')
    recommended_messages: Optional[Any] = Field(default=None, alias='recommendedMessages')

class RoomCyoaSettingApiDto(ZetaModel):
    pass

class RoomFeature(ZetaModel):
    pass

class RoomInfoBoxSettingApiDto(ZetaModel):
    pass

class RoomIntrosBeforeSelectionResponse(ZetaModel):
    intro_messages: Optional[Any] = Field(default=None, alias='introMessages')

class RoomModelSettingApiDto(ZetaModel):
    chat_model_config: Optional[Any] = Field(default=None, alias='chatModelConfig')

class RoomOrderByProperty(ZetaModel):
    pass

class RotationGesture(ZetaModel):
    rotation_change: Optional[Any] = Field(default=None, alias='rotationChange')

class Round(ZetaModel):
    pass

class S(ZetaModel):
    pass

class SCRAP_PREVIEW_THUMBNAIL_BORDER_RADIUS(ZetaModel):
    pass

class SCRAP_PREVIEW_THUMBNAIL_HEIGHT(ZetaModel):
    pass

class SCRAP_PREVIEW_THUMBNAIL_WIDTH(ZetaModel):
    pass

class SDK_VERSION(ZetaModel):
    pass

class SEARCH(ZetaModel):
    pass

class SIGNUP_ROAS_IN_DAY1_WINDOW_HOURS(ZetaModel):
    pass

class SKIP(ZetaModel):
    pass

class SLIDE_ANIMATION_DURATION(ZetaModel):
    pass

class SLOPE_FACTOR(ZetaModel):
    pass

class SLOW_PAINT_MAX_REPORT_MS(ZetaModel):
    pass

class SLOW_PAINT_REPORT_MS(ZetaModel):
    pass

class SPEND_CREDITS(ZetaModel):
    pass

class STALL_THRESHOLD_MS(ZetaModel):
    pass

class START_TRIAL(ZetaModel):
    pass

class SUBSCRIBE(ZetaModel):
    pass

class SVGMatrix(ZetaModel):
    a: Optional[Any] = Field(default=None, alias='a')
    c: Optional[Any] = Field(default=None, alias='c')
    e: Optional[Any] = Field(default=None, alias='e')
    b: Optional[Any] = Field(default=None, alias='b')
    d: Optional[Any] = Field(default=None, alias='d')
    f: Optional[Any] = Field(default=None, alias='f')

class SVGPoint(ZetaModel):
    x: Optional[Any] = Field(default=None, alias='x')
    y: Optional[Any] = Field(default=None, alias='y')

class SYNC_RETRY_INTERVAL_MS(ZetaModel):
    pass

class SYNC_RETRY_LIMIT_MS(ZetaModel):
    pass

class SafetyGuideBottomSheetOnCreatingCharacterShown(ZetaModel):
    pass

class SameValue(ZetaModel):
    pass

class SampleVoiceResponse(ZetaModel):
    pass

class SaveBackdropFilter(ZetaModel):
    pass

class SaveCTM(ZetaModel):
    pass

class SaveContestSubmissionRequest(ZetaModel):
    content: Optional[Any] = Field(default=None, alias='content')

class SaveContestSubmissionResponse(ZetaModel):
    submitted_at: Optional[Any] = Field(default=None, alias='submittedAt')

class SaveLayer(ZetaModel):
    pass

class SavePaint(ZetaModel):
    pass

class SceneInfoBoxInitialValue(ZetaModel):
    pass

class SceneInfoBoxItemConfig(ZetaModel):
    pass

class SceneInfoBoxItemConfigDate(ZetaModel):
    pass

class SceneInfoBoxItemConfigLocation(ZetaModel):
    pass

class SceneInfoBoxItemConfigSituation(ZetaModel):
    pass

class SceneInfoBoxItemConfigTime(ZetaModel):
    pass

class SceneInfoBoxItemConfigWeather(ZetaModel):
    pass

class SceneInfoBoxItemType(ZetaModel):
    pass

class ScrappedPlotOrderByProperty(ZetaModel):
    pass

class ScreenTransition(ZetaModel):
    swipe_right: Optional[Any] = Field(default=None, alias='SwipeRight')
    swipe_left: Optional[Any] = Field(default=None, alias='SwipeLeft')
    swipe_down: Optional[Any] = Field(default=None, alias='SwipeDown')
    swipe_up: Optional[Any] = Field(default=None, alias='SwipeUp')
    horizontal: Optional[Any] = Field(default=None, alias='Horizontal')
    vertical: Optional[Any] = Field(default=None, alias='Vertical')
    two_dimensional: Optional[Any] = Field(default=None, alias='TwoDimensional')
    swipe_right_fade: Optional[Any] = Field(default=None, alias='SwipeRightFade')

class ScreenshotButtonManager(ZetaModel):
    pass

class ScrollViewComponent(ZetaModel):
    pass

class SearchResultOrder(ZetaModel):
    pass

class SecFromTime(ZetaModel):
    pass

class SecondaryButton(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class SectionContent(ZetaModel):
    pass

class SectionContentApiDto(ZetaModel):
    pass

class SelectUserChatProfileRequest(ZetaModel):
    pass

class SelectUserPlotChatProfileRequest(ZetaModel):
    pass

class SelectedCharacterSkinApiDto(ZetaModel):
    pass

class SendSmsRequest(ZetaModel):
    pass

class SenderType(ZetaModel):
    pass

class ServerSentEventString(ZetaModel):
    pass

class ServiceAccountSsoCodeRequest(ZetaModel):
    pass

class ServiceAccountTokenRequest(ZetaModel):
    target_entity: Optional[Any] = Field(default=None, alias='targetEntity')

class ServiceAccountTokenResponse(ZetaModel):
    pass

class ServicePlatform(ZetaModel):
    pass

class SetNumberFormatUnitOptions(ZetaModel):
    pass

class SetUserPreferredGenresRequest(ZetaModel):
    pass

class SettledPurchaseOrderIds(ZetaModel):
    pass

class Shopper(ZetaModel):
    pass

class ShouldWarnOnWithdrawalResponse(ZetaModel):
    pass

class ShowcaseApiDto(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ShowcasePlotApiDto(ZetaModel):
    creator: Optional[Any] = Field(default=None, alias='creator')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class ShownAnnouncementPopupIdList(ZetaModel):
    pass

class SignUpResponse(ZetaModel):
    pass

class SignupRoasInDay1SentUserId(ZetaModel):
    pass

class SnapshotPurchasePopupShown(ZetaModel):
    pass

class SnapshotShareNudgeShown(ZetaModel):
    pass

class SnapshotTooltipShown(ZetaModel):
    pass

class SpeakerConvention(ZetaModel):
    pass

class SpeakerPosition(ZetaModel):
    pass

class SpecialCurationHomeTabApiDto(ZetaModel):
    title_image: Optional[Any] = Field(default=None, alias='titleImage')

class SpecialCurationImageApiDto(ZetaModel):
    pass

class SpecialCurationPaybackApiDto(ZetaModel):
    pass

class SpecialCurationPlotApiDto(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')
    title_image: Optional[Any] = Field(default=None, alias='titleImage')

class SpecialCurationResponse(ZetaModel):
    start_at: Optional[Any] = Field(default=None, alias='startAt')
    end_at: Optional[Any] = Field(default=None, alias='endAt')
    splash: Optional[Any] = Field(default=None, alias='splash')
    home_tab: Optional[Any] = Field(default=None, alias='homeTab')
    special_tab: Optional[Any] = Field(default=None, alias='specialTab')
    plots: Optional[Any] = Field(default=None, alias='plots')
    payback: Optional[Any] = Field(default=None, alias='payback')

class SpecialCurationSpecialTabApiDto(ZetaModel):
    title_image: Optional[Any] = Field(default=None, alias='titleImage')
    caption_image: Optional[Any] = Field(default=None, alias='captionImage')

class SpecialCurationSplashApiDto(ZetaModel):
    title_image: Optional[Any] = Field(default=None, alias='titleImage')

class SpecialSplashSnapshot(ZetaModel):
    pass

class Square(ZetaModel):
    pass

class SsoAccessTokenApiDto(ZetaModel):
    pass

class SsoAccessTokenRequest(ZetaModel):
    pass

class SsoCodeApiDto(ZetaModel):
    pass

class StatDuration(ZetaModel):
    pass

class State(ZetaModel):
    pass

class StatusCodes(ZetaModel):
    pass

class StoreAgeSignal(ZetaModel):
    pass

class StoreAgeSignalAndroid(ZetaModel):
    pass

class StoreAgeSignalIos(ZetaModel):
    pass

class StorytellingStyle(ZetaModel):
    pass

class Stroke(ZetaModel):
    pass

class StyleCollection(ZetaModel):
    pass

class StylePreset(ZetaModel):
    pass

class SubmitContestApplicationRequest(ZetaModel):
    pass

class SubmitQuizSelectionRequest(ZetaModel):
    selection: Optional[Any] = Field(default=None, alias='selection')

class SubmitRefreshTaskRequest(ZetaModel):
    pass

class SupportAnnouncementApiDto(ZetaModel):
    pass

class SupportCategoryApiDto(ZetaModel):
    pass

class SupportCategoryDisplayType(ZetaModel):
    pass

class SupportCategoryType(ZetaModel):
    pass

class SyntheticError(ZetaModel):
    pass

class SystemNotificationPermissionShown(ZetaModel):
    pass

class T(ZetaModel):
    pass

class TICK_MS(ZetaModel):
    pass

class TITLE_MAX_LENGTH(ZetaModel):
    pass

class TRACE_FLAG_NONE(ZetaModel):
    pass

class TRACE_FLAG_SAMPLED(ZetaModel):
    pass

class TURBO_MODULES_AGGREGATE_OP(ZetaModel):
    pass

class TURBO_MODULES_AGGREGATE_ORIGIN(ZetaModel):
    pass

class TabInfo(ZetaModel):
    pass

class TagTermTranslationResponse(ZetaModel):
    pass

class TargetEntity(ZetaModel):
    pass

class Tense(ZetaModel):
    pass

class TestKeywordRequest(ZetaModel):
    pass

class TestKeywordResponse(ZetaModel):
    pass

class TestPlotKeywordType(ZetaModel):
    pass

class TextAbusingType(ZetaModel):
    pass

class TimeClip(ZetaModel):
    pass

class TimeFromYear(ZetaModel):
    pass

class TimeZone(ZetaModel):
    pass

class Title(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class ToNumber(ZetaModel):
    pass

class ToObject(ZetaModel):
    pass

class ToPrimitive(ZetaModel):
    pass

class ToRawFixed(ZetaModel):
    formatted_string: Optional[Any] = Field(default=None, alias='formattedString')
    rounded_number: Optional[Any] = Field(default=None, alias='roundedNumber')
    integer_digits_count: Optional[Any] = Field(default=None, alias='integerDigitsCount')
    rounding_magnitude: Optional[Any] = Field(default=None, alias='roundingMagnitude')

class ToRawPrecision(ZetaModel):
    formatted_string: Optional[Any] = Field(default=None, alias='formattedString')
    rounded_number: Optional[Any] = Field(default=None, alias='roundedNumber')
    integer_digits_count: Optional[Any] = Field(default=None, alias='integerDigitsCount')
    rounding_magnitude: Optional[Any] = Field(default=None, alias='roundingMagnitude')

class ToString(ZetaModel):
    pass

class Token(ZetaModel):
    pass

class TokenApiDto(ZetaModel):
    pass

class TokenIssuer(ZetaModel):
    pass

class TossBrandpayCardApiDto(ZetaModel):
    color: Optional[Any] = Field(default=None, alias='color')

class TossBrandpayWebhookData(ZetaModel):
    pass

class TossBrandpayWebhookRequest(ZetaModel):
    data: Optional[Any] = Field(default=None, alias='data')

class TossDirectPaymentMethodApiDto(ZetaModel):
    pass

class TossDirectPaymentMethodCode(ZetaModel):
    pass

class TossPaymentMethodsResponse(ZetaModel):
    brandpay_cards: Optional[Any] = Field(default=None, alias='brandpayCards')
    direct_methods: Optional[Any] = Field(default=None, alias='directMethods')
    promotional_discount: Optional[Any] = Field(default=None, alias='promotionalDiscount')

class TossPaymentsConfirmationRequest(ZetaModel):
    pass

class TossPaymentsPaymentType(ZetaModel):
    pass

class TossPaymentsRequest(ZetaModel):
    pass

class TossPaymentsResponse(ZetaModel):
    pass

class TossPaymentsUserCancellationRequest(ZetaModel):
    pass

class TossPromotionalDiscountApiDto(ZetaModel):
    pass

class TransformationType(ZetaModel):
    pass

class TranslatedPollApiDto(ZetaModel):
    options: Optional[Any] = Field(default=None, alias='options')

class TranslatedPollOptionApiDto(ZetaModel):
    pass

class TranslatedTextBlockApiDto(ZetaModel):
    pass

class TrickOrTreatCharacterApiDto(ZetaModel):
    pass

class TrickOrTreatClaimApiDto(ZetaModel):
    play: Optional[Any] = Field(default=None, alias='play')

class TrickOrTreatContactRequest(ZetaModel):
    pass

class TrickOrTreatDrawDayApiDto(ZetaModel):
    pass

class TrickOrTreatGiftApiDto(ZetaModel):
    pass

class TrickOrTreatGiftCardTier(ZetaModel):
    pass

class TrickOrTreatGiftItemApiDto(ZetaModel):
    gift: Optional[Any] = Field(default=None, alias='gift')
    received_at: Optional[Any] = Field(default=None, alias='receivedAt')

class TrickOrTreatGiftType(ZetaModel):
    pass

class TrickOrTreatHomeApiDto(ZetaModel):
    next_chance_at: Optional[Any] = Field(default=None, alias='nextChanceAt')
    current_play: Optional[Any] = Field(default=None, alias='currentPlay')

class TrickOrTreatListDrawsApiDto(ZetaModel):
    days: Optional[Any] = Field(default=None, alias='days')

class TrickOrTreatListGiftsApiDto(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class TrickOrTreatListRecentWinsApiDto(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class TrickOrTreatListWinningsApiDto(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class TrickOrTreatPlayApiDto(ZetaModel):
    character: Optional[Any] = Field(default=None, alias='character')
    gift: Optional[Any] = Field(default=None, alias='gift')
    expires_at: Optional[Any] = Field(default=None, alias='expiresAt')

class TrickOrTreatPlayStatus(ZetaModel):
    pass

class TrickOrTreatPrize(ZetaModel):
    pass

class TrickOrTreatRecentWinApiDto(ZetaModel):
    pass

class TrickOrTreatReplyRequest(ZetaModel):
    pass

class TrickOrTreatWinningApiDto(ZetaModel):
    deadline_at: Optional[Any] = Field(default=None, alias='deadlineAt')

class Type(ZetaModel):
    pass

class U(ZetaModel):
    pass

class UNKNOWN_FUNCTION(ZetaModel):
    pass

class UNLOCK_ACHIEVEMENT(ZetaModel):
    pass

class UNPAINTED_REATTACH_MS(ZetaModel):
    pass

class UnblockHashtagRequest(ZetaModel):
    pass

class UnblockPlotRequest(ZetaModel):
    pass

class UnblockUserRequest(ZetaModel):
    pass

class Unknown(ZetaModel):
    pass

class UnlimitNudgeBottomSheetShown(ZetaModel):
    pass

class UnlimitNudgeByAbusingBottomSheet(ZetaModel):
    pass

class UnresolvedLinkingPath(ZetaModel):
    pass

class UpdateAppPushSettingRequest(ZetaModel):
    pass

class UpdateAppPushTokenRequest(ZetaModel):
    pass

class UpdateButton(ZetaModel):
    pass

class UpdateCandidateRequest(ZetaModel):
    pass

class UpdateCandidateResponse(ZetaModel):
    pass

class UpdateCommentSettingRequest(ZetaModel):
    pass

class UpdateFeedPostCommentRequest(ZetaModel):
    pass

class UpdateFollowingCreatorNotificationEnabledRequest(ZetaModel):
    pass

class UpdateHalloweenPluginSkinApiDto(ZetaModel):
    pass

class UpdateLorebookItemRequest(ZetaModel):
    pass

class UpdateLorebookRequest(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class UpdateMessageBookmarkTitleRequest(ZetaModel):
    pass

class UpdatePlotCharacterApiDto(ZetaModel):
    pass

class UpdatePlotCharacterImageRequest(ZetaModel):
    pass

class UpdatePlotCharacterImageResponse(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class UpdatePlotChatProfileApiDto(ZetaModel):
    pass

class UpdatePlotChatProfileImageRequest(ZetaModel):
    pass

class UpdatePlotChatProfileImageResponse(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class UpdatePlotCommentRequest(ZetaModel):
    pass

class UpdatePlotCoverImageRequest(ZetaModel):
    pass

class UpdatePlotCoverImageResponse(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class UpdatePlotDraftRequest(ZetaModel):
    pass

class UpdatePlotIntroBackgroundAudioRequest(ZetaModel):
    pass

class UpdatePlotIntroBackgroundAudioResponse(ZetaModel):
    pass

class UpdatePlotIntroCoverImageRequest(ZetaModel):
    pass

class UpdatePlotIntroCoverImageResponse(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class UpdatePlotIntroImageCaptionRequest(ZetaModel):
    pass

class UpdatePlotIntroImagesRequest(ZetaModel):
    pass

class UpdatePlotIntroImagesResponse(ZetaModel):
    images: Optional[Any] = Field(default=None, alias='images')

class UpdatePlotPluginEntryApiDto(ZetaModel):
    pass

class UpdatePlotPrivateRequest(ZetaModel):
    pass

class UpdatePlotStatusRequest(ZetaModel):
    pass

class UpdatePlotStatusRequestStatus(ZetaModel):
    pass

class UpdateRoomCyoaSettingRequest(ZetaModel):
    pass

class UpdateRoomInfoBoxSettingRequest(ZetaModel):
    pass

class UpdateRoomIntroRequest(ZetaModel):
    pass

class UpdateRoomModelSettingRequest(ZetaModel):
    pass

class UpdateRoomRequest(ZetaModel):
    pass

class UpdateUserChatProfileImageRequest(ZetaModel):
    crop_coordinates: Optional[Any] = Field(default=None, alias='cropCoordinates')

class UpdateUserCoverImageRequest(ZetaModel):
    crop_coordinates: Optional[Any] = Field(default=None, alias='cropCoordinates')

class UpdateUserCoverImageResponse(ZetaModel):
    pass

class UpdateUserPlotChatProfileImageRequest(ZetaModel):
    crop_coordinates: Optional[Any] = Field(default=None, alias='cropCoordinates')

class UpdateUserProfileImageRequest(ZetaModel):
    crop_coordinates: Optional[Any] = Field(default=None, alias='cropCoordinates')

class UpdateUserProfileImageResponse(ZetaModel):
    pass

class UpdateZetaPassStartAtRequest(ZetaModel):
    start_at: Optional[Any] = Field(default=None, alias='startAt')

class UpdateZetaPassSubscribedUntilRequest(ZetaModel):
    subscribed_until: Optional[Any] = Field(default=None, alias='subscribedUntil')

class UpdatedAtDesc(ZetaModel):
    pass

class UsageVoucherApiDto(ZetaModel):
    spec: Optional[Any] = Field(default=None, alias='spec')
    display: Optional[Any] = Field(default=None, alias='display')
    expires_at: Optional[Any] = Field(default=None, alias='expiresAt')
    active_until: Optional[Any] = Field(default=None, alias='activeUntil')

class UsageVoucherDisplayText(ZetaModel):
    pass

class UsageVoucherKind(ZetaModel):
    pass

class UsageVoucherSpec(ZetaModel):
    pass

class UsageVoucherSpecAdFree(ZetaModel):
    pass

class UsageVoucherSpecChatTurn(ZetaModel):
    plot_scope: Optional[Any] = Field(default=None, alias='plotScope')

class UsageVoucherSpecPlotImageGeneration(ZetaModel):
    pass

class UsageVoucherSpecZetaPass(ZetaModel):
    pass

class UsageVoucherStatus(ZetaModel):
    pass

class UserAccountBlockApiDto(ZetaModel):
    start_at: Optional[Any] = Field(default=None, alias='startAt')
    end_at: Optional[Any] = Field(default=None, alias='endAt')

class UserApiDto(ZetaModel):
    pass

class UserBadgeApiDto(ZetaModel):
    pass

class UserBlockRequest(ZetaModel):
    pass

class UserCharacterVoiceSettingApiDto(ZetaModel):
    pass

class UserChatProfileApiDto(ZetaModel):
    pass

class UserChatProfileListResponse(ZetaModel):
    user_chat_profiles: Optional[Any] = Field(default=None, alias='userChatProfiles')

class UserContactStatusFilter(ZetaModel):
    pass

class UserCreatorCapabilitiesResponse(ZetaModel):
    pass

class UserExternalRelationApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class UserGenreRankingResponse(ZetaModel):
    genres: Optional[Any] = Field(default=None, alias='genres')

class UserId(ZetaModel):
    pass

class UserLastActiveResponse(ZetaModel):
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class UserMeResponse(ZetaModel):
    additional_auth_expires_at: Optional[Any] = Field(default=None, alias='additionalAuthExpiresAt')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    tier: Optional[Any] = Field(default=None, alias='tier')

class UserMeResponseTier(ZetaModel):
    expired_at: Optional[Any] = Field(default=None, alias='expiredAt')

class UserPersonaApiDto(ZetaModel):
    pass

class UserPlotChatProfileApiDto(ZetaModel):
    pass

class UserPlotChatProfileWithSelectedApiDto(ZetaModel):
    pass

class UserPushType(ZetaModel):
    pass

class UsernameResponse(ZetaModel):
    pass

class V(ZetaModel):
    pass

class VALUE(ZetaModel):
    pass

class VIEW_CONTENT(ZetaModel):
    pass

class VariableContext(ZetaModel):
    pass

class VariableContextProvider(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')
    children: Optional[Any] = Field(default=None, alias='children')

class VerifyRefreshTokenRequest(ZetaModel):
    pass

class VerifySmsRequest(ZetaModel):
    pass

class VirtualizedListCellContextProvider(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')
    children: Optional[Any] = Field(default=None, alias='children')

class VirtualizedListContext(ZetaModel):
    pass

class VirtualizedListContextProvider(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')
    children: Optional[Any] = Field(default=None, alias='children')

class VirtualizedListContextResetter(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')
    children: Optional[Any] = Field(default=None, alias='children')

class VoiceAgeGroup(ZetaModel):
    pass

class VoiceApiDto(ZetaModel):
    pass

class VoiceSettingApiDto(ZetaModel):
    pass

class VoiceTagApiDto(ZetaModel):
    pass

class VoiceTemplateApiDto(ZetaModel):
    setting: Optional[Any] = Field(default=None, alias='setting')
    tags: Optional[Any] = Field(default=None, alias='tags')

class VoteFeedPostPollRequest(ZetaModel):
    pass

class VoteFeedPostPollResponse(ZetaModel):
    poll: Optional[Any] = Field(default=None, alias='poll')

class W(ZetaModel):
    pass

class WEBP(ZetaModel):
    pass

class WINDOW(ZetaModel):
    pass

class WarmupResponse(ZetaModel):
    pass

class Watch(ZetaModel):
    name: Optional[Any] = Field(default=None, alias='name')

class WebRefundRequestItemApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class WebRefundRequestItemStatus(ZetaModel):
    pass

class WebRefundRequestResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')
    refunded_at: Optional[Any] = Field(default=None, alias='refundedAt')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')
    updated_at: Optional[Any] = Field(default=None, alias='updatedAt')

class WebRefundRequestStatus(ZetaModel):
    pass

class WebRefundRequestSummaryApiDto(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class WebSocket(ZetaModel):
    pass

class WebToken(ZetaModel):
    pass

class WebviewEngineResolved(ZetaModel):
    pass

class WeekDay(ZetaModel):
    pass

class WithdrawalReportType(ZetaModel):
    pass

class Wrap(ZetaModel):
    pass

class XMLHttpRequest(ZetaModel):
    pass

class YearFromTime(ZetaModel):
    pass

class Z(ZetaModel):
    pass

class ZLabsFeatureCondition(ZetaModel):
    pass

class ZLabsFeatureConditionInfo(ZetaModel):
    pass

class ZLabsFeatureConditionsResponse(ZetaModel):
    conditions: Optional[Any] = Field(default=None, alias='conditions')

class ZLabsFeaturePlotApiDto(ZetaModel):
    pass

class ZLabsFeaturePlotListResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ZLabsFirstChatRewardApiDto(ZetaModel):
    pass

class ZLabsFirstChatRewardCompleted(ZetaModel):
    pass

class ZLabsFirstChatRewardInProgress(ZetaModel):
    pass

class ZLabsFirstChatRewardRewarded(ZetaModel):
    pass

class ZLabsPlotListResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ZLabsPlotSearchOrder(ZetaModel):
    pass

class ZLabsPlotSummaryApiDto(ZetaModel):
    pass

class ZLabsRandomPopularPlotsResponse(ZetaModel):
    plots: Optional[Any] = Field(default=None, alias='plots')

class ZLabsRecentPlayApiDto(ZetaModel):
    pass

class ZLabsRecentPlaysResponse(ZetaModel):
    items: Optional[Any] = Field(default=None, alias='items')

class ZetaPassAppStoreRequest(ZetaModel):
    pass

class ZetaPassBrandpaySubscribeRequest(ZetaModel):
    pass

class ZetaPassChangePaymentMethodRequest(ZetaModel):
    pass

class ZetaPassCodaPayChangePaymentMethodRequest(ZetaModel):
    pass

class ZetaPassCodaPaySubscribeRequest(ZetaModel):
    pass

class ZetaPassOneDayPassConfirmRequest(ZetaModel):
    pass

class ZetaPassOneDayPassOrderRequest(ZetaModel):
    pass

class ZetaPassOneDayPassOrderResponse(ZetaModel):
    pass

class ZetaPassOneDayPassResponse(ZetaModel):
    expires_at: Optional[Any] = Field(default=None, alias='expiresAt')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class ZetaPassPaymentMethodResponse(ZetaModel):
    pass

class ZetaPassPlatform(ZetaModel):
    pass

class ZetaPassPlayStoreRequest(ZetaModel):
    pass

class ZetaPassProConversionPreviewResponse(ZetaModel):
    pass

class ZetaPassProConversionStatusResponse(ZetaModel):
    pass

class ZetaPassPromotionConsentStatus(ZetaModel):
    pass

class ZetaPassPromotionEligibility(ZetaModel):
    pass

class ZetaPassPromotionEligibilityResponse(ZetaModel):
    pass

class ZetaPassPromotionEligibilityTooltipShown(ZetaModel):
    pass

class ZetaPassRedeemBlockedReason(ZetaModel):
    pass

class ZetaPassRefundEligibilityResponse(ZetaModel):
    subscription_created_at: Optional[Any] = Field(default=None, alias='subscriptionCreatedAt')
    refund_deadline: Optional[Any] = Field(default=None, alias='refundDeadline')
    coin_usage: Optional[Any] = Field(default=None, alias='coinUsage')

class ZetaPassRefundResultResponse(ZetaModel):
    refunded_at: Optional[Any] = Field(default=None, alias='refundedAt')

class ZetaPassRenewalReminderRequest(ZetaModel):
    pass

class ZetaPassRenewalReminderTiming(ZetaModel):
    pass

class ZetaPassStatusResponse(ZetaModel):
    pass

class ZetaPassStatusResponseNone(ZetaModel):
    pass

class ZetaPassStatusResponseOneDayPass(ZetaModel):
    expires_at: Optional[Any] = Field(default=None, alias='expiresAt')

class ZetaPassStatusResponseProOnly(ZetaModel):
    expired_at: Optional[Any] = Field(default=None, alias='expiredAt')

class ZetaPassStatusResponseSubscription(ZetaModel):
    subscribed_at: Optional[Any] = Field(default=None, alias='subscribedAt')
    subscribed_until: Optional[Any] = Field(default=None, alias='subscribedUntil')

class ZetaPassSubscriptionResponse(ZetaModel):
    subscribed_until: Optional[Any] = Field(default=None, alias='subscribedUntil')

class ZetaPassSubscriptionStatus(ZetaModel):
    pass

class ZetaPassVoucherRedeemabilityResponse(ZetaModel):
    pass

class ZwitterMessageItem(ZetaModel):
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class ZwitterMessageListResponse(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class ZwitterMessageSort(ZetaModel):
    pass

class _(ZetaModel):
    pass

class _A(ZetaModel):
    pass

class _B(ZetaModel):
    pass

class _C(ZetaModel):
    pass

class _INTERNAL_setDeferSegmentSpanCapture(ZetaModel):
    pass

class __RUNTIME_KIND(ZetaModel):
    pass

class __SENTRY_RN_GLOBAL_ERROR_BUS__(ZetaModel):
    subscribers: Optional[Any] = Field(default=None, alias='subscribers')

class __active(ZetaModel):
    pass

class __closure(ZetaModel):
    translate_x: Optional[Any] = Field(default=None, alias='translateX')

class __frameTimestamp(ZetaModel):
    pass

class __initData(ZetaModel):
    pass

class __nativeTag(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')

class __reanimatedLoggerConfig(ZetaModel):
    pass

class __resetHomeFirstScreenImageGateForTest(ZetaModel):
    pass

class __resetLowEndDeviceForTest(ZetaModel):
    pass

class __resetMemoryProfileForTest(ZetaModel):
    pass

class __resetRecoveryForTest(ZetaModel):
    pass

class __resetResumeSchedulerForTest(ZetaModel):
    pass

class __workletHash(ZetaModel):
    pass

class _aborted(ZetaModel):
    pass

class _alpha(ZetaModel):
    pass

class _animationFrame(ZetaModel):
    pass

class _anyBlankStartTime(ZetaModel):
    pass

class _appLoaded(ZetaModel):
    pass

class _append(ZetaModel):
    pass

class _blob(ZetaModel):
    pass

class _bufferIndex(ZetaModel):
    pass

class _callID(ZetaModel):
    pass

class _captureAppStart(ZetaModel):
    pass

class _clearAppStartEndData(ZetaModel):
    pass

class _clearRootComponentCreationTimestampMs(ZetaModel):
    pass

class _closeFlow(ZetaModel):
    tokenize: Optional[Any] = Field(default=None, alias='tokenize')

class _context(ZetaModel):
    pass

class _dispatchInstances(ZetaModel):
    pass

class _dispatchListeners(ZetaModel):
    pass

class _errorOriginal(ZetaModel):
    pass

class _events(ZetaModel):
    pass

class _eventsCount(ZetaModel):
    pass

class _experiments(ZetaModel):
    pass

class _extendAppStart(ZetaModel):
    pass

class _finishExtendedAppStart(ZetaModel):
    pass

class _frameTime(ZetaModel):
    pass

class _getExtendedAppStartSpan(ZetaModel):
    pass

class _handlers(ZetaModel):
    pass

class _hiPriInProgress(ZetaModel):
    pass

class _incrementalEvents(ZetaModel):
    pass

class _initialVelocity(ZetaModel):
    pass

class _isCancelled(ZetaModel):
    pass

class _isMounted(ZetaModel):
    pass

class _lastFlush(ZetaModel):
    pass

class _lastPosition(ZetaModel):
    pass

class _lastTime(ZetaModel):
    pass

class _lastVelocity(ZetaModel):
    pass

class _length(ZetaModel):
    pass

class _line(ZetaModel):
    pass

class _maxListeners(ZetaModel):
    pass

class _method(ZetaModel):
    pass

class _mostlyBlankStartTime(ZetaModel):
    pass

class _n(ZetaModel):
    pass

class _name(ZetaModel):
    pass

class _names(ZetaModel):
    pass

class _node(ZetaModel):
    pass

class _onUpdate(ZetaModel):
    pass

class _pairs(ZetaModel):
    pass

class _partials(ZetaModel):
    pass

class _point(ZetaModel):
    area_start: Optional[Any] = Field(default=None, alias='areaStart')
    area_end: Optional[Any] = Field(default=None, alias='areaEnd')
    line_start: Optional[Any] = Field(default=None, alias='lineStart')
    line_end: Optional[Any] = Field(default=None, alias='lineEnd')
    point: Optional[Any] = Field(default=None, alias='point')

class _pressOutDelayTimeout(ZetaModel):
    pass

class _pseudo(ZetaModel):
    name: Optional[Any] = Field(default=None, alias='name')
    old: Optional[Any] = Field(default=None, alias='old')
    new: Optional[Any] = Field(default=None, alias='new')

class _queue(ZetaModel):
    pass

class _readyState(ZetaModel):
    pass

class _resetPendingCallbackCalls(ZetaModel):
    pass

class _resetWrappedModules(ZetaModel):
    pass

class _resizeObserverId(ZetaModel):
    resize_observer_id: Optional[Any] = Field(default=None, alias='resizeObserverId')
    target: Optional[Any] = Field(default=None, alias='target')
    box: Optional[Any] = Field(default=None, alias='box')

class _result(ZetaModel):
    pass

class _setAppStartEndData(ZetaModel):
    pass

class _setRootComponentCreationTimestampMs(ZetaModel):
    pass

class _startPosition(ZetaModel):
    pass

class _startTime(ZetaModel):
    pass

class _state(ZetaModel):
    pass

class _status(ZetaModel):
    pass

class _targetInst(ZetaModel):
    pass

class _timeout(ZetaModel):
    pass

class _touchActivateTime(ZetaModel):
    pass

class _touchState(ZetaModel):
    signal: Optional[Any] = Field(default=None, alias='signal')
    native_timestamp: Optional[Any] = Field(default=None, alias='nativeTimestamp')

class _updateAppStartEndFrames(ZetaModel):
    pass

class _updateCellsToRenderTimeoutID(ZetaModel):
    pass

class _updateSpan(ZetaModel):
    pass

class _url(ZetaModel):
    pass

class _value(ZetaModel):
    pass

class _x(ZetaModel):
    pass

class _x0(ZetaModel):
    pass

class _x1(ZetaModel):
    pass

class _x2(ZetaModel):
    pass

class _x3(ZetaModel):
    pass

class _x4(ZetaModel):
    pass

class _x5(ZetaModel):
    pass

class _y(ZetaModel):
    pass

class _y0(ZetaModel):
    pass

class _y1(ZetaModel):
    pass

class _y2(ZetaModel):
    pass

class _y3(ZetaModel):
    pass

class _y4(ZetaModel):
    pass

class _y5(ZetaModel):
    pass

class _z(ZetaModel):
    pass

class a(ZetaModel):
    a: Optional[Any] = Field(default=None, alias='a')
    c: Optional[Any] = Field(default=None, alias='c')
    e: Optional[Any] = Field(default=None, alias='e')
    b: Optional[Any] = Field(default=None, alias='b')
    d: Optional[Any] = Field(default=None, alias='d')
    f: Optional[Any] = Field(default=None, alias='f')

class aborted(ZetaModel):
    pass

class acceptDeepLinkUri(ZetaModel):
    pass

class acceptedAt(ZetaModel):
    pass

class accessibilityLabel(ZetaModel):
    pass

class accessibilityRole(ZetaModel):
    on_press: Optional[Any] = Field(default=None, alias='onPress')
    ref: Optional[Any] = Field(default=None, alias='ref')

class accessible(ZetaModel):
    pass

class acknowledgePurchaseAndroid(ZetaModel):
    pass

class acquireImagePickerLock(ZetaModel):
    pass

class active(ZetaModel):
    pass

class activeOffsetXStart(ZetaModel):
    pass

class activeOffsetYStart(ZetaModel):
    change_x: Optional[Any] = Field(default=None, alias='changeX')
    change_y: Optional[Any] = Field(default=None, alias='changeY')

class activeOpacity(ZetaModel):
    opacity: Optional[Any] = Field(default=None, alias='opacity')

class addBreadcrumb(ZetaModel):
    timestamp: Optional[Any] = Field(default=None, alias='timestamp')

class addChildSpanToSpan(ZetaModel):
    pass

class addClickKeypressInstrumentationHandler(ZetaModel):
    pass

class addConsoleInstrumentationFilter(ZetaModel):
    pass

class addConsoleInstrumentationHandler(ZetaModel):
    pass

class addContentChangedListener(ZetaModel):
    pass

class addMeasurement(ZetaModel):
    pass

class addMetadataToStackFrames(ZetaModel):
    pass

class addPointerEvent(ZetaModel):
    projection_node: Optional[Any] = Field(default=None, alias='ProjectionNode')
    measure_layout: Optional[Any] = Field(default=None, alias='MeasureLayout')

class addPointerInfo(ZetaModel):
    pass

class addPreviousTraceSpanLink(ZetaModel):
    pass

class addStatusMessageAttribute(ZetaModel):
    pass

class after(ZetaModel):
    pass

class afterLoc(ZetaModel):
    pass

class aggregateReady(ZetaModel):
    pass

class align(ZetaModel):
    pass

class allowedElements(ZetaModel):
    pass

class allowsFullscreenVideo(ZetaModel):
    pass

class allowsInlineMediaPlayback(ZetaModel):
    pass

class alpha(ZetaModel):
    pass

class alt(ZetaModel):
    pass

class alternate(ZetaModel):
    pass

class amazon(ZetaModel):
    user_id: Optional[Any] = Field(default=None, alias='userId')

class amplitude(ZetaModel):
    pass

class androidLayerType(ZetaModel):
    pass

class animatedEventHandler(ZetaModel):
    pass

class animatedHandlers(ZetaModel):
    pass

class animatedProps(ZetaModel):
    props: Optional[Any] = Field(default=None, alias='props')
    animated_props: Optional[Any] = Field(default=None, alias='animatedProps')

class animation(ZetaModel):
    pass

class animations(ZetaModel):
    pass

class ansi16(ZetaModel):
    pass

class ansi256(ZetaModel):
    open: Optional[Any] = Field(default=None, alias='open')
    close: Optional[Any] = Field(default=None, alias='close')

class appStartIntegration(ZetaModel):
    pass

class appendErrors(ZetaModel):
    pass

class applyDeclarations(ZetaModel):
    target: Optional[Any] = Field(default=None, alias='target')
    path: Optional[Any] = Field(default=None, alias='path')
    important: Optional[Any] = Field(default=None, alias='important')
    slot: Optional[Any] = Field(default=None, alias='slot')
    value: Optional[Any] = Field(default=None, alias='value')

class args(ZetaModel):
    pass

class argument(ZetaModel):
    pass

class aroundFourCutId(ZetaModel):
    limit: Optional[Any] = Field(default=None, alias='limit')

class asNumber(ZetaModel):
    pass

class _assert(ZetaModel):
    pass

class assignRef(ZetaModel):
    pass

class _async(ZetaModel):
    pass

class attachAggregateToTransactionEvent(ZetaModel):
    pass

class attachers(ZetaModel):
    pass

class attachments(ZetaModel):
    pass

class attemptToResolveRelativeTarget(ZetaModel):
    pass

class attributes(ZetaModel):
    pass

class auto_retried(ZetaModel):
    pass

class automaticallyAdjustContentInsets(ZetaModel):
    pass

class b(ZetaModel):
    pass

class backgroundColor(ZetaModel):
    pass

class before(ZetaModel):
    pass

class beginAsyncEvent(ZetaModel):
    pass

class beginEvent(ZetaModel):
    pass

class beginRefundRequestIOS(ZetaModel):
    pass

class bgGray(ZetaModel):
    pass

class bgGrey(ZetaModel):
    pass

class bindScopeToEmitter(ZetaModel):
    pass

class borderless(ZetaModel):
    pass

class bottom(ZetaModel):
    pass

class bottomOffset(ZetaModel):
    pass

class bounceIn(ZetaModel):
    pass

class bounceInOut(ZetaModel):
    pass

class bounceOut(ZetaModel):
    pass

class bounces(ZetaModel):
    pass

class browserPerformanceTimeOrigin(ZetaModel):
    pass

class bufferedAmount(ZetaModel):
    message: Optional[Any] = Field(default=None, alias='message')

class buildEmptyDaily(ZetaModel):
    length: Optional[Any] = Field(default=None, alias='length')

class buildInteractionSeries(ZetaModel):
    by_language: Optional[Any] = Field(default=None, alias='byLanguage')
    totals: Optional[Any] = Field(default=None, alias='totals')

class build_id(ZetaModel):
    pass

class bundleValueUnpacker(ZetaModel):
    pass

class buttonId(ZetaModel):
    pass

class c(ZetaModel):
    pass

class calculateProps(ZetaModel):
    pass

class calculatedTargetDeltas(ZetaModel):
    pass

class callMicrotasks(ZetaModel):
    pass

class callbacks(ZetaModel):
    pass

class callingCode(ZetaModel):
    pass

class camelizeKebabCase(ZetaModel):
    pass

class canPresentExternalPurchaseNoticeIOS(ZetaModel):
    pass

class canTrackVelocity(ZetaModel):
    owner: Optional[Any] = Field(default=None, alias='owner')

class cancel(ZetaModel):
    pass

class cancelButtonTintColor(ZetaModel):
    pass

class cancelRefetch(ZetaModel):
    pass

class captureAppStart(ZetaModel):
    pass

class catchLoc(ZetaModel):
    try_loc: Optional[Any] = Field(default=None, alias='tryLoc')

class cause(ZetaModel):
    pass

class checkGestureCallbacksForWorklets(ZetaModel):
    pass

class checkHomeFirstScreenImagesReleased(ZetaModel):
    pass

class child(ZetaModel):
    pass

class childLanes(ZetaModel):
    pass

class children(ZetaModel):
    pass

class chosenFormat(ZetaModel):
    international: Optional[Any] = Field(default=None, alias='international')
    national_prefix: Optional[Any] = Field(default=None, alias='nationalPrefix')

class chromeStackLineParser(ZetaModel):
    filename: Optional[Any] = Field(default=None, alias='filename')
    function: Optional[Any] = Field(default=None, alias='function')

class className(ZetaModel):
    pass

class classifyLowEndDevice(ZetaModel):
    pass

class clearGlobalQueryErrorHandler(ZetaModel):
    pass

class clearPendingDeepLink(ZetaModel):
    pass

class clearRequested(ZetaModel):
    pass

class clearTossPayments(ZetaModel):
    pass

class clearTransactionIOS(ZetaModel):
    pass

class clipPath(ZetaModel):
    pass

class clipRule(ZetaModel):
    pass

class cmyk(ZetaModel):
    pass

class code(ZetaModel):
    pass

class collapseKey(ZetaModel):
    pass

class colno(ZetaModel):
    pass

class color(ZetaModel):
    pass

class column(ZetaModel):
    kind: Optional[Any] = Field(default=None, alias='kind')
    message: Optional[Any] = Field(default=None, alias='message')
    location: Optional[Any] = Field(default=None, alias='location')

class columnHeights(ZetaModel):
    width: Optional[Any] = Field(default=None, alias='width')
    height: Optional[Any] = Field(default=None, alias='height')

class comma(ZetaModel):
    pass

class compatibilityFlags(ZetaModel):
    pass

class compiler(ZetaModel):
    pass

class computeGestureTranslation(ZetaModel):
    pass

class computeOffsetIfSizeChanged(ZetaModel):
    pass

class conditions(ZetaModel):
    pass

class config(ZetaModel):
    pass

class confirmOnDeviceIOS(ZetaModel):
    pass

class confirmWithIapkit(ZetaModel):
    pass

class consistentTraceSampling(ZetaModel):
    pass

class constructor(ZetaModel):
    pass

class consumeBottomInset(ZetaModel):
    pass

class consumeLeftInset(ZetaModel):
    pass

class consumePendingDeepLink(ZetaModel):
    pass

class consumePurchaseAndroid(ZetaModel):
    pass

class consumeRightInset(ZetaModel):
    pass

class consumeTopInset(ZetaModel):
    pass

class containerStyle(ZetaModel):
    background_color: Optional[Any] = Field(default=None, alias='backgroundColor')

class contentHeight(ZetaModel):
    y: Optional[Any] = Field(default=None, alias='y')
    view_height: Optional[Any] = Field(default=None, alias='viewHeight')
    content_height: Optional[Any] = Field(default=None, alias='contentHeight')

class contentInsetAdjustmentBehavior(ZetaModel):
    pass

class contentType(ZetaModel):
    pass

class context(ZetaModel):
    pass

class contexts(ZetaModel):
    pass

class convertPropertiesToArrays(ZetaModel):
    pass

class convertPropertyToArray(ZetaModel):
    pass

class convertSpanLinksForEnvelope(ZetaModel):
    pass

class copy(ZetaModel):
    pass

class counterEvent(ZetaModel):
    pass

class createBillingProgramReportingDetailsAndroid(ZetaModel):
    pass

class createChildSpanJSON(ZetaModel):
    op: Optional[Any] = Field(default=None, alias='op')
    trace_id: Optional[Any] = Field(default=None, alias='trace_id')
    parent_span_id: Optional[Any] = Field(default=None, alias='parent_span_id')
    origin: Optional[Any] = Field(default=None, alias='origin')

class createDOMRectList(ZetaModel):
    pass

class createDomVisualElement(ZetaModel):
    allow_projection: Optional[Any] = Field(default=None, alias='allowProjection')

class createFormControl(ZetaModel):
    pass

class createFrameScope(ZetaModel):
    skia: Optional[Any] = Field(default=None, alias='Skia')
    track: Optional[Any] = Field(default=None, alias='track')
    dispose: Optional[Any] = Field(default=None, alias='dispose')

class createHTMLCollection(ZetaModel):
    pass

class createHermesProfileChunk(ZetaModel):
    stack_id: Optional[Any] = Field(default=None, alias='stack_id')
    thread_id: Optional[Any] = Field(default=None, alias='thread_id')
    timestamp: Optional[Any] = Field(default=None, alias='timestamp')

class createNodeList(ZetaModel):
    pass

class createPurchaseFlow(ZetaModel):
    pass

class createRoundedRectPath(ZetaModel):
    x: Optional[Any] = Field(default=None, alias='x')
    y: Optional[Any] = Field(default=None, alias='y')

class createSdkPurchaseFlow(ZetaModel):
    pass

class createSpanJSON(ZetaModel):
    pass

class createStackParser(ZetaModel):
    pass

class createSyntheticError(ZetaModel):
    name: Optional[Any] = Field(default=None, alias='name')
    setup_once: Optional[Any] = Field(default=None, alias='setupOnce')
    process_event: Optional[Any] = Field(default=None, alias='processEvent')

class createTokenClass(ZetaModel):
    pass

class crossAxisLength(ZetaModel):
    width: Optional[Any] = Field(default=None, alias='width')
    height: Optional[Any] = Field(default=None, alias='height')

class crossOrigin(ZetaModel):
    pass

class curX(ZetaModel):
    pass

class curY(ZetaModel):
    pass

class currency(ZetaModel):
    pass

class currencyDisplay(ZetaModel):
    pass

class currencySign(ZetaModel):
    pass

class current(ZetaModel):
    pass

class currentAverage(ZetaModel):
    pass

class currentColumn(ZetaModel):
    pass

class currentCount(ZetaModel):
    pass

class currentDirection(ZetaModel):
    pass

class currentEntitlementIOS(ZetaModel):
    pass

class currentPageX(ZetaModel):
    pass

class currentPageY(ZetaModel):
    pass

class currentTarget(ZetaModel):
    pass

class currentTimeStamp(ZetaModel):
    pass

class curve(ZetaModel):
    pass

class customBubblingEventTypes(ZetaModel):
    pass

class customDirectEventTypes(ZetaModel):
    pass

class customTransactionSource(ZetaModel):
    pass

class cx(ZetaModel):
    pass

class cy(ZetaModel):
    pass

class d(ZetaModel):
    pass

class data(ZetaModel):
    pass

class dataDetectorTypes(ZetaModel):
    pass

class date(ZetaModel):
    pass

class dateTime(ZetaModel):
    pass

class dateTimestampInSeconds(ZetaModel):
    pass

class day(ZetaModel):
    pass

class debug(ZetaModel):
    pass

class debug_meta(ZetaModel):
    pass

class decelerationRate(ZetaModel):
    pass

class deepLinkToSubscriptions(ZetaModel):
    pass

class deepLinkToSubscriptionsIOS(ZetaModel):
    pass

class default(ZetaModel):
    children: Optional[Any] = Field(default=None, alias='children')

class defaultProps(ZetaModel):
    pass

class defaultRequestInstrumentationOptions(ZetaModel):
    pass

class defaultSidecarUrl(ZetaModel):
    pass

class defaultStackLineParsers(ZetaModel):
    pass

class defaultStackParser(ZetaModel):
    pass

class defaultTransactionSource(ZetaModel):
    pass

class deferBreadcrumbNativeSync(ZetaModel):
    pass

class defined(ZetaModel):
    pass

class delay(ZetaModel):
    pass

class delayPressOut(ZetaModel):
    pass

class deletions(ZetaModel):
    pass

class delta(ZetaModel):
    pass

class dependencies(ZetaModel):
    context: Optional[Any] = Field(default=None, alias='context')
    memoized_value: Optional[Any] = Field(default=None, alias='memoizedValue')
    next: Optional[Any] = Field(default=None, alias='next')

class depth(ZetaModel):
    pass

class dequal(ZetaModel):
    pass

class describeNavigation(ZetaModel):
    pass

class describeUrl(ZetaModel):
    pass

class destination(ZetaModel):
    pass

class destructiveButtonIndices(ZetaModel):
    pass

class detectRedirects(ZetaModel):
    pass

class devServerUrl(ZetaModel):
    pass

class developerProvidedBillingListenerAndroid(ZetaModel):
    remove: Optional[Any] = Field(default=None, alias='remove')

class deviceContextIntegration(ZetaModel):
    name: Optional[Any] = Field(default=None, alias='name')
    setup_once: Optional[Any] = Field(default=None, alias='setupOnce')
    process_event: Optional[Any] = Field(default=None, alias='processEvent')

class device_cpu_frequencies(ZetaModel):
    pass

class device_is_emulator(ZetaModel):
    pass

class device_locale(ZetaModel):
    pass

class device_manufacturer(ZetaModel):
    pass

class device_model(ZetaModel):
    pass

class device_os_name(ZetaModel):
    pass

class device_os_version(ZetaModel):
    pass

class device_physical_memory_bytes(ZetaModel):
    pass

class devtools(ZetaModel):
    cleanup: Optional[Any] = Field(default=None, alias='cleanup')

class digits(ZetaModel):
    pass

class direction(ZetaModel):
    pass

class dirtyFields(ZetaModel):
    pass

class disableFeedbackOnShake(ZetaModel):
    pass

class disableScrollOnKeyboardHide(ZetaModel):
    pass

class disabled(ZetaModel):
    pass

class disabledButtonTintColor(ZetaModel):
    pass

class dispatch(ZetaModel):
    current: Optional[Any] = Field(default=None, alias='current')

class dispatchConfig(ZetaModel):
    pass

class dispatchTrustedEvent(ZetaModel):
    pass

class display(ZetaModel):
    pass

class displayName(ZetaModel):
    nitro_id: Optional[Any] = Field(default=None, alias='nitroId')
    on_nitro_id_change: Optional[Any] = Field(default=None, alias='onNitroIdChange')

class disposeRecording(ZetaModel):
    pass

class dist(ZetaModel):
    pass

class distance(ZetaModel):
    pass

class distance2D(ZetaModel):
    pass

class dom(ZetaModel):
    pass

class domain(ZetaModel):
    pass

class drag(ZetaModel):
    pass

class draggable(ZetaModel):
    style: Optional[Any] = Field(default=None, alias='style')
    transform: Optional[Any] = Field(default=None, alias='transform')
    transform_origin: Optional[Any] = Field(default=None, alias='transformOrigin')
    vars: Optional[Any] = Field(default=None, alias='vars')

class drawDistance(ZetaModel):
    pass

class drm(ZetaModel):
    pass

class dsc(ZetaModel):
    pass

class dsn(ZetaModel):
    pass

class duration(ZetaModel):
    pass

class dx(ZetaModel):
    ref: Optional[Any] = Field(default=None, alias='ref')

class dy(ZetaModel):
    pass

class e(ZetaModel):
    pass

class edgeMode(ZetaModel):
    pass

class elementType(ZetaModel):
    pass

class emitTooltipTouch(ZetaModel):
    children: Optional[Any] = Field(default=None, alias='children')

class enableBillingProgramAndroid(ZetaModel):
    pass

class enableFeedbackOnShake(ZetaModel):
    pass

class enableInp(ZetaModel):
    pass

class enableLongAnimationFrame(ZetaModel):
    pass

class enableLongTask(ZetaModel):
    pass

class enableReportPageLoaded(ZetaModel):
    pass

class enableSyncToNative(ZetaModel):
    pass

class enabled(ZetaModel):
    pass

class encodeToBase64(ZetaModel):
    pass

class end(ZetaModel):
    line: Optional[Any] = Field(default=None, alias='line')
    column: Optional[Any] = Field(default=None, alias='column')
    offset: Optional[Any] = Field(default=None, alias='offset')

class endAsyncEvent(ZetaModel):
    pass

class endConnection(ZetaModel):
    pass

class endEntrySession(ZetaModel):
    pass

class endEvent(ZetaModel):
    pass

class ensureReliablePerformanceTimeOrigin(ZetaModel):
    pass

class enterEntrySession(ZetaModel):
    position: Optional[Any] = Field(default=None, alias='position')

class entryNonce(ZetaModel):
    cursor: Optional[Any] = Field(default=None, alias='cursor')

class enumKey(ZetaModel):
    pass

class environment(ZetaModel):
    pass

class error(ZetaModel):
    pass

class errorMessage(ZetaModel):
    pass

class errorText(ZetaModel):
    pass

class errors(ZetaModel):
    pass

class event(ZetaModel):
    pass

class event_id(ZetaModel):
    pass

class events(ZetaModel):
    pass

class exception(ZetaModel):
    frames: Optional[Any] = Field(default=None, alias='frames')

class exception_id(ZetaModel):
    pass

class exhaustiveCheck(ZetaModel):
    pass

class expected(ZetaModel):
    offset: Optional[Any] = Field(default=None, alias='offset')
    line: Optional[Any] = Field(default=None, alias='line')
    column: Optional[Any] = Field(default=None, alias='column')

class exponent(ZetaModel):
    pass

class exports(ZetaModel):
    rgb: Optional[Any] = Field(default=None, alias='rgb')
    hsl: Optional[Any] = Field(default=None, alias='hsl')
    hsv: Optional[Any] = Field(default=None, alias='hsv')
    hwb: Optional[Any] = Field(default=None, alias='hwb')
    cmyk: Optional[Any] = Field(default=None, alias='cmyk')
    xyz: Optional[Any] = Field(default=None, alias='xyz')
    lab: Optional[Any] = Field(default=None, alias='lab')
    lch: Optional[Any] = Field(default=None, alias='lch')
    hex: Optional[Any] = Field(default=None, alias='hex')
    keyword: Optional[Any] = Field(default=None, alias='keyword')
    ansi16: Optional[Any] = Field(default=None, alias='ansi16')
    ansi256: Optional[Any] = Field(default=None, alias='ansi256')
    hcg: Optional[Any] = Field(default=None, alias='hcg')
    apple: Optional[Any] = Field(default=None, alias='apple')
    gray: Optional[Any] = Field(default=None, alias='gray')

class extensions(ZetaModel):
    pass

class extent(ZetaModel):
    pass

class externalSubtitles(ZetaModel):
    pass

class extraKeyboardSpace(ZetaModel):
    pass

class extractGestureRelations(ZetaModel):
    wait_for: Optional[Any] = Field(default=None, alias='waitFor')
    simultaneous_handlers: Optional[Any] = Field(default=None, alias='simultaneousHandlers')
    blocks_handlers: Optional[Any] = Field(default=None, alias='blocksHandlers')

class f(ZetaModel):
    pass

class failOffsetXStart(ZetaModel):
    pass

class failOffsetYStart(ZetaModel):
    pass

class failures(ZetaModel):
    pass

class featureBundle(ZetaModel):
    pass

class featureFlags(ZetaModel):
    pass

class fetch(ZetaModel):
    pass

class fetchProducts(ZetaModel):
    pass

class fill(ZetaModel):
    fill: Optional[Any] = Field(default=None, alias='fill')
    align: Optional[Any] = Field(default=None, alias='align')
    sign: Optional[Any] = Field(default=None, alias='sign')
    symbol: Optional[Any] = Field(default=None, alias='symbol')
    zero: Optional[Any] = Field(default=None, alias='zero')
    width: Optional[Any] = Field(default=None, alias='width')
    comma: Optional[Any] = Field(default=None, alias='comma')
    precision: Optional[Any] = Field(default=None, alias='precision')
    trim: Optional[Any] = Field(default=None, alias='trim')
    type_: Optional[Any] = Field(default=None, alias='type')

class filter(ZetaModel):
    pass

class filterConfig(ZetaModel):
    pass

class filterStyles(ZetaModel):
    animated_styles: Optional[Any] = Field(default=None, alias='animatedStyles')
    css_style: Optional[Any] = Field(default=None, alias='cssStyle')

class finalKeyframe(ZetaModel):
    pass

class finallyLoc(ZetaModel):
    pass

class find(ZetaModel):
    pass

class findEntrySession(ZetaModel):
    pass

class findGesture(ZetaModel):
    pass

class findHandler(ZetaModel):
    pass

class findHandlerByTestID(ZetaModel):
    pass

class findNodeHandle(ZetaModel):
    pass

class findOldGestureHandler(ZetaModel):
    pass

class finishTransaction(ZetaModel):
    pass

class finished(ZetaModel):
    pass

class fired(ZetaModel):
    pass

class firstContext(ZetaModel):
    pass

class flags(ZetaModel):
    pass

class flattenArray(ZetaModel):
    pass

class floodColor(ZetaModel):
    ref: Optional[Any] = Field(default=None, alias='ref')

class floodOpacity(ZetaModel):
    pass

class flush(ZetaModel):
    pass

class flushPeriodicAggregate(ZetaModel):
    total_call_count: Optional[Any] = Field(default=None, alias='total_call_count')
    total_error_count: Optional[Any] = Field(default=None, alias='total_error_count')
    total_duration_ms: Optional[Any] = Field(default=None, alias='total_duration_ms')
    unique_methods: Optional[Any] = Field(default=None, alias='unique_methods')
    modules: Optional[Any] = Field(default=None, alias='modules')

class focusTimer(ZetaModel):
    pass

class focused(ZetaModel):
    pass

class font(ZetaModel):
    pass

class foreground(ZetaModel):
    pass

class formControl(ZetaModel):
    pass

class format(ZetaModel):
    pass

class formatToParts(ZetaModel):
    pass

class found(ZetaModel):
    pass

class freezeIndex(ZetaModel):
    pass

class frozen(ZetaModel):
    pass

class g(ZetaModel):
    pass

class gcTime(ZetaModel):
    pass

class geckoStackLineParser(ZetaModel):
    pass

class generateDatabaseId(ZetaModel):
    pass

class generateFirestoreId(ZetaModel):
    pass

class genre(ZetaModel):
    pass

class gesture(ZetaModel):
    pass

class gestureAnimations(ZetaModel):
    pass

class gestureRelations(ZetaModel):
    pass

class get(ZetaModel):
    model: Optional[Any] = Field(default=None, alias='model')
    value: Optional[Any] = Field(default=None, alias='value')

class getAckTimeoutMs(ZetaModel):
    pass

class getActionFromState(ZetaModel):
    pass

class getActiveEntrySession(ZetaModel):
    pass

class getActiveSpan(ZetaModel):
    pass

class getActiveSubscriptions(ZetaModel):
    pass

class getAllTransactionsIOS(ZetaModel):
    pass

class getAnalytics(ZetaModel):
    pass

class getAppInstanceId(ZetaModel):
    pass

class getAppTransactionIOS(ZetaModel):
    pass

class getAvailablePurchases(ZetaModel):
    pass

class getBarLabelPosition(ZetaModel):
    x: Optional[Any] = Field(default=None, alias='x')
    y: Optional[Any] = Field(default=None, alias='y')

class getBillingChoiceInfoAndroid(ZetaModel):
    pass

class getBundleStartTimestampMs(ZetaModel):
    pass

class getCanonicalLocales(ZetaModel):
    pass

class getCapturedScopesOnSpan(ZetaModel):
    scope: Optional[Any] = Field(default=None, alias='scope')
    isolation_scope: Optional[Any] = Field(default=None, alias='isolationScope')

class getCarouselDirectionSign(ZetaModel):
    pass

class getComponentName(ZetaModel):
    pass

class getCurrentProps(ZetaModel):
    pass

class getDataFromUri(ZetaModel):
    pass

class getEntryStallKind(ZetaModel):
    pass

class getEventHandlerAttribute(ZetaModel):
    pass

class getEventTargetParent(ZetaModel):
    pass

class getEventTypePropName(ZetaModel):
    bubbled: Optional[Any] = Field(default=None, alias='bubbled')
    captured: Optional[Any] = Field(default=None, alias='captured')

class getExternalPurchaseCustomLinkTokenIOS(ZetaModel):
    pass

class getFilenameToMetadataMap(ZetaModel):
    pass

class getFramesFromEvent(ZetaModel):
    pass

class getFramesToPop(ZetaModel):
    pass

class getFunctionName(ZetaModel):
    pass

class getGoogleAnalyticsClientId(ZetaModel):
    pass

class getHorizontalStackOffsetType(ZetaModel):
    pass

class getHttpRequestData(ZetaModel):
    url: Optional[Any] = Field(default=None, alias='url')
    headers: Optional[Any] = Field(default=None, alias='headers')

class getHybridObjectConstructor(ZetaModel):
    pass

class getInstanceHandle(ZetaModel):
    pass

class getInteractionCount(ZetaModel):
    pass

class getInteractionHandler(ZetaModel):
    pass

class getLatestChildSpanEndTimestamp(ZetaModel):
    pass

class getLocationHref(ZetaModel):
    pass

class getMetadataForUrl(ZetaModel):
    pass

class getNativeElementReference(ZetaModel):
    pass

class getNativeNodeReference(ZetaModel):
    pass

class getNativeTextReference(ZetaModel):
    pass

class getNavDecisionTag(ZetaModel):
    pass

class getNextHandlerTag(ZetaModel):
    pass

class getNormalizationDepthOverrideHint(ZetaModel):
    pass

class getOpacity(ZetaModel):
    pass

class getOrCreateModularInstance(ZetaModel):
    pass

class getOwnerDocument(ZetaModel):
    pass

class getParent(ZetaModel):
    pass

class getPendingTransactionsIOS(ZetaModel):
    pass

class getPlacementSession(ZetaModel):
    pass

class getPreviousTraceFromSessionStorage(ZetaModel):
    pass

class getPrewarmProgress(ZetaModel):
    ms_since_host_mount: Optional[Any] = Field(default=None, alias='ms_since_host_mount')
    ms_since_document_load_start: Optional[Any] = Field(default=None, alias='ms_since_document_load_start')
    ms_since_nav_decision: Optional[Any] = Field(default=None, alias='ms_since_nav_decision')
    prewarm_ready: Optional[Any] = Field(default=None, alias='prewarm_ready')

class getPromotedProductIOS(ZetaModel):
    pass

class getPublicInstanceFromInstanceHandle(ZetaModel):
    pass

class getRNSentryModule(ZetaModel):
    pass

class getReactNativeModule(ZetaModel):
    pass

class getReceiptDataIOS(ZetaModel):
    pass

class getResolvedLowEndDevice(ZetaModel):
    pass

class getRootSpan(ZetaModel):
    pass

class getSequenceAttribute(ZetaModel):
    key: Optional[Any] = Field(default=None, alias='key')
    value: Optional[Any] = Field(default=None, alias='value')

class getSessionId(ZetaModel):
    pass

class getShadowNodeWrapperFromRef(ZetaModel):
    pass

class getSimpleStatus(ZetaModel):
    pass

class getSpanDescendants(ZetaModel):
    pass

class getStackedBarTouchSegmentIndex(ZetaModel):
    pass

class getStatusMessage(ZetaModel):
    pass

class getStorefront(ZetaModel):
    pass

class getStreamedSpanLinks(ZetaModel):
    span_id: Optional[Any] = Field(default=None, alias='span_id')
    trace_id: Optional[Any] = Field(default=None, alias='trace_id')
    sampled: Optional[Any] = Field(default=None, alias='sampled')
    attributes: Optional[Any] = Field(default=None, alias='attributes')

class getTimeOriginMilliseconds(ZetaModel):
    pass

class getTransactionJwsIOS(ZetaModel):
    pass

class getVegaIapModule(ZetaModel):
    pass

class gfmFootnotes(ZetaModel):
    pass

class gfmStrikethroughFromMarkdown(ZetaModel):
    strikethrough: Optional[Any] = Field(default=None, alias='strikethrough')

class gfmStrikethroughToMarkdown(ZetaModel):
    delete: Optional[Any] = Field(default=None, alias='delete')

class gfmTagfilterHtml(ZetaModel):
    pass

class google(ZetaModel):
    purchase_token: Optional[Any] = Field(default=None, alias='purchaseToken')

class gray(ZetaModel):
    bg_black: Optional[Any] = Field(default=None, alias='bgBlack')
    bg_red: Optional[Any] = Field(default=None, alias='bgRed')
    bg_green: Optional[Any] = Field(default=None, alias='bgGreen')
    bg_yellow: Optional[Any] = Field(default=None, alias='bgYellow')
    bg_blue: Optional[Any] = Field(default=None, alias='bgBlue')
    bg_magenta: Optional[Any] = Field(default=None, alias='bgMagenta')
    bg_cyan: Optional[Any] = Field(default=None, alias='bgCyan')
    bg_white: Optional[Any] = Field(default=None, alias='bgWhite')
    bg_black_bright: Optional[Any] = Field(default=None, alias='bgBlackBright')
    bg_red_bright: Optional[Any] = Field(default=None, alias='bgRedBright')
    bg_green_bright: Optional[Any] = Field(default=None, alias='bgGreenBright')
    bg_yellow_bright: Optional[Any] = Field(default=None, alias='bgYellowBright')
    bg_blue_bright: Optional[Any] = Field(default=None, alias='bgBlueBright')
    bg_magenta_bright: Optional[Any] = Field(default=None, alias='bgMagentaBright')
    bg_cyan_bright: Optional[Any] = Field(default=None, alias='bgCyanBright')
    bg_white_bright: Optional[Any] = Field(default=None, alias='bgWhiteBright')

class grey(ZetaModel):
    pass

class group(ZetaModel):
    pass

class groupCollapsed(ZetaModel):
    pass

class groupEnd(ZetaModel):
    pass

class h(ZetaModel):
    brighter: Optional[Any] = Field(default=None, alias='brighter')
    darker: Optional[Any] = Field(default=None, alias='darker')
    rgb: Optional[Any] = Field(default=None, alias='rgb')

class hadTransitionLastUpdate(ZetaModel):
    pass

class handleGlobalQueryError(ZetaModel):
    pass

class handlerIDToTag(ZetaModel):
    pass

class handlersLength(ZetaModel):
    handler: Optional[Any] = Field(default=None, alias='handler')
    index: Optional[Any] = Field(default=None, alias='index')

class handlersRef(ZetaModel):
    fulfilled: Optional[Any] = Field(default=None, alias='fulfilled')
    rejected: Optional[Any] = Field(default=None, alias='rejected')
    synchronous: Optional[Any] = Field(default=None, alias='synchronous')
    run_when: Optional[Any] = Field(default=None, alias='runWhen')

class hapticManager(ZetaModel):
    pass

class has(ZetaModel):
    pass

class hasActiveSubscriptions(ZetaModel):
    pass

class hasAnimated(ZetaModel):
    pass

class hasBeenMounted(ZetaModel):
    pass

class hasContent(ZetaModel):
    pass

class hasExternalRelations(ZetaModel):
    pass

class hasRenderedProgressively(ZetaModel):
    pass

class hasSkipNormalizationHint(ZetaModel):
    pass

class headerLeftBarButtonItems(ZetaModel):
    pass

class headerRightBarButtonItems(ZetaModel):
    pass

class headingRank(ZetaModel):
    pass

class height(ZetaModel):
    pass

class helperText(ZetaModel):
    pass

class hideFeedbackButton(ZetaModel):
    pass

class hideKeyboardAccessoryView(ZetaModel):
    pass

class hideScreenshotButton(ZetaModel):
    pass

class history(ZetaModel):
    pass

class hitSlop(ZetaModel):
    pass

class holdHomeFirstScreenImage(ZetaModel):
    pass

class homeScroll(ZetaModel):
    pass

class hour(ZetaModel):
    pass

class hourCycle(ZetaModel):
    pass

class hoverGestureHandlerProps(ZetaModel):
    pass

class hsl(ZetaModel):
    pass

class hsv(ZetaModel):
    pass

class htmlTreeAsString(ZetaModel):
    pass

class hwb(ZetaModel):
    pass

class icon(ZetaModel):
    pass

class id(ZetaModel):
    set: Optional[Any] = Field(default=None, alias='set')
    commit: Optional[Any] = Field(default=None, alias='commit')
    remove: Optional[Any] = Field(default=None, alias='remove')

class identifier(ZetaModel):
    pass

class ignoreNextOnError(ZetaModel):
    pass

class ignorePerformanceApiSpans(ZetaModel):
    pass

class ignoreResourceSpans(ZetaModel):
    pass

class ignoreStrict(ZetaModel):
    pass

class image_url(ZetaModel):
    pass

class importedDefault(ZetaModel):
    pass

class inCodeText(ZetaModel):
    pass

class indeterminate(ZetaModel):
    pass

class index(ZetaModel):
    pass

class info(ZetaModel):
    pass

class init(ZetaModel):
    pass

class initConnection(ZetaModel):
    pass

class initInteractionCountPolyfill(ZetaModel):
    pass

class initUnique(ZetaModel):
    pass

class initialWindowMetrics(ZetaModel):
    pass

class initialWindowSafeAreaInsets(ZetaModel):
    pass

class initializeAnalytics(ZetaModel):
    pass

class initializeOnCreation(ZetaModel):
    pass

class initiateOnDeviceConversionMeasurementWithEmailAddress(ZetaModel):
    pass

class initiateOnDeviceConversionMeasurementWithHashedEmailAddress(ZetaModel):
    pass

class initiateOnDeviceConversionMeasurementWithHashedPhoneNumber(ZetaModel):
    pass

class initiateOnDeviceConversionMeasurementWithPhoneNumber(ZetaModel):
    pass

class installCustomSerializableUnpacker(ZetaModel):
    pass

class installLazyBundleLoader(ZetaModel):
    pass

class installLazyBundleRegistrar(ZetaModel):
    pass

class installRemoteFunctionUnpacker(ZetaModel):
    pass

class installShareableGuestUnpacker(ZetaModel):
    pass

class installShareableHostUnpacker(ZetaModel):
    pass

class installSynchronizableUnpacker(ZetaModel):
    pass

class installValueUnpacker(ZetaModel):
    pass

class instrumentConsole(ZetaModel):
    pass

class instrumentDOM(ZetaModel):
    pass

class instrumentNavigation(ZetaModel):
    pass

class instrumentOutgoingRequests(ZetaModel):
    headers: Optional[Any] = Field(default=None, alias='headers')

class instrumentPageLoad(ZetaModel):
    pass

class instrumentTrailingCallbacks(ZetaModel):
    pass

class integrations(ZetaModel):
    integrations: Optional[Any] = Field(default=None, alias='integrations')
    default_integrations: Optional[Any] = Field(default=None, alias='defaultIntegrations')

class international(ZetaModel):
    pass

class invalidateApis(ZetaModel):
    pass

class invert(ZetaModel):
    a: Optional[Any] = Field(default=None, alias='a')
    b: Optional[Any] = Field(default=None, alias='b')
    c: Optional[Any] = Field(default=None, alias='c')
    d: Optional[Any] = Field(default=None, alias='d')
    e: Optional[Any] = Field(default=None, alias='e')
    f: Optional[Any] = Field(default=None, alias='f')

class invertExtent(ZetaModel):
    pass

class isAndroid(ZetaModel):
    pass

class isAnimated(ZetaModel):
    pass

class isAnimationBlocked(ZetaModel):
    pass

class isAxiosError(ZetaModel):
    pass

class isBillingProgramAvailableAndroid(ZetaModel):
    pass

class isBrowser(ZetaModel):
    pass

class isBundleModeEnabled(ZetaModel):
    pass

class isDOMError(ZetaModel):
    pass

class isDOMException(ZetaModel):
    pass

class isDefaultPrevented(ZetaModel):
    pass

class isDirty(ZetaModel):
    pass

class isElement(ZetaModel):
    pass

class isEligibleForExternalPurchaseCustomLinkIOS(ZetaModel):
    pass

class isEligibleForIntroOfferIOS(ZetaModel):
    pass

class isEnabled(ZetaModel):
    pass

class isError(ZetaModel):
    pass

class isErrorEvent(ZetaModel):
    pass

class isErrorLike(ZetaModel):
    pass

class isEvent(ZetaModel):
    pass

class isExitComplete(ZetaModel):
    pass

class isFirstLayoutComplete(ZetaModel):
    pass

class isFocused(ZetaModel):
    pass

class isFormatXMLElementFn(ZetaModel):
    pass

class isIOS(ZetaModel):
    pass

class isInstanceOf(ZetaModel):
    pass

class isKeyboardDismissingTap(ZetaModel):
    pass

class isLoading(ZetaModel):
    pass

class isMacOS(ZetaModel):
    pass

class isMissingLocaleDataError(ZetaModel):
    pass

class isNearToNow(ZetaModel):
    pass

class isNegative(ZetaModel):
    pass

class isNeutral(ZetaModel):
    pass

class isNitroReady(ZetaModel):
    pass

class isObjectLike(ZetaModel):
    pass

class isParameterizedString(ZetaModel):
    pass

class isPlainObject(ZetaModel):
    pass

class isPositive(ZetaModel):
    pass

class isPresent(ZetaModel):
    pass

class isPrimitive(ZetaModel):
    pass

class isProcessing(ZetaModel):
    pass

class isProjectionDirty(ZetaModel):
    pass

class isPropagationStopped(ZetaModel):
    pass

class isRRect(ZetaModel):
    pass

class isRect(ZetaModel):
    pass

class isRegExp(ZetaModel):
    pass

class isRequest(ZetaModel):
    pass

class isShakeListenerActive(ZetaModel):
    pass

class isShareable(ZetaModel):
    pass

class isShareableRef(ZetaModel):
    pass

class isSharedProjectionDirty(ZetaModel):
    pass

class isSharedValue(ZetaModel):
    pass

class isSpaHistoryLoadEvent(ZetaModel):
    pass

class isStandardIOS(ZetaModel):
    pass

class isStrictEqual(ZetaModel):
    pass

class isString(ZetaModel):
    pass

class isStructurallyValidLanguageTag(ZetaModel):
    pass

class isSupported(ZetaModel):
    pass

class isSynchronizable(ZetaModel):
    pass

class isSyntheticEvent(ZetaModel):
    pass

class isTVOS(ZetaModel):
    pass

class isThenable(ZetaModel):
    pass

class isTransactionVerifiedIOS(ZetaModel):
    pass

class isTransformDirty(ZetaModel):
    pass

class isUnicodeLanguageSubtag(ZetaModel):
    pass

class isUnicodeRegionSubtag(ZetaModel):
    pass

class isUnicodeScriptSubtag(ZetaModel):
    pass

class isValid(ZetaModel):
    pass

class isValidRubberBandConfig(ZetaModel):
    pass

class isValidating(ZetaModel):
    pass

class isVueViewModel(ZetaModel):
    pass

class isWeb(ZetaModel):
    pass

class isWorkletFunction(ZetaModel):
    pass

class items(ZetaModel):
    pass

class javaScriptEnabled(ZetaModel):
    pass

class js_is_low_end_device(ZetaModel):
    pass

class js_low_end_reason(ZetaModel):
    pass

class k(ZetaModel):
    pass

class k1(ZetaModel):
    ref: Optional[Any] = Field(default=None, alias='ref')

class k2(ZetaModel):
    pass

class k3(ZetaModel):
    pass

class k4(ZetaModel):
    pass

class kReactNativeNotifeeForegroundServiceHeadlessTask(ZetaModel):
    pass

class kReactNativeNotifeeNotificationBackgroundEvent(ZetaModel):
    pass

class kReactNativeNotifeeNotificationEvent(ZetaModel):
    pass

class kebabizeCamelCase(ZetaModel):
    pass

class key(ZetaModel):
    pass

class keyword(ZetaModel):
    pass

class kind(ZetaModel):
    pass

class l(ZetaModel):
    pass

class lab(ZetaModel):
    pass

class label(ZetaModel):
    pass

class landAfterRecovery(ZetaModel):
    pass

class lanes(ZetaModel):
    pass

class lastAppState(ZetaModel):
    pass

class lastBackgroundAt(ZetaModel):
    duration_since_background_ms: Optional[Any] = Field(default=None, alias='durationSinceBackgroundMs')
    from_state: Optional[Any] = Field(default=None, alias='fromState')

class lastCodePushSyncAt(ZetaModel):
    pass

class lastCubicCtrlX(ZetaModel):
    pass

class lastCubicCtrlY(ZetaModel):
    pass

class lastEffect(ZetaModel):
    pass

class lastQuadCtrlX(ZetaModel):
    pass

class lastQuadCtrlY(ZetaModel):
    pass

class lastTimestamp(ZetaModel):
    pass

class lastTimestampMs(ZetaModel):
    last_fired_at_ms: Optional[Any] = Field(default=None, alias='lastFiredAtMs')

class lastUpdateTime(ZetaModel):
    pass

class lastWasTag(ZetaModel):
    pass

class latestPanInfo(ZetaModel):
    pass

class latestPointerEvent(ZetaModel):
    pass

class latestTransactionIOS(ZetaModel):
    pass

class launchExternalLinkAndroid(ZetaModel):
    pass

class layout(ZetaModel):
    pass

class layoutAnchor(ZetaModel):
    pass

class layoutGroup(ZetaModel):
    pass

class lch(ZetaModel):
    pass

class left(ZetaModel):
    pass

class legacyTopInsetBehavior(ZetaModel):
    pass

class length(ZetaModel):
    pass

class level(ZetaModel):
    values: Optional[Any] = Field(default=None, alias='values')

class lineX0(ZetaModel):
    pass

class lineX1(ZetaModel):
    pass

class lineY0(ZetaModel):
    pass

class lineY1(ZetaModel):
    pass

class lineno(ZetaModel):
    pass

class linkPreviousTrace(ZetaModel):
    pass

class linkTraces(ZetaModel):
    pass

class list(ZetaModel):
    pass

class listenerCount(ZetaModel):
    pass

class literal(ZetaModel):
    pass

class loadTossPayments(ZetaModel):
    src: Optional[Any] = Field(default=None, alias='src')
    namespace: Optional[Any] = Field(default=None, alias='namespace')

class locale(ZetaModel):
    pass

class location(ZetaModel):
    pass

class log(ZetaModel):
    pass

class logAddPaymentInfo(ZetaModel):
    pass

class logAddShippingInfo(ZetaModel):
    pass

class logAddToCart(ZetaModel):
    pass

class logAddToWishlist(ZetaModel):
    pass

class logAppOpen(ZetaModel):
    pass

class logBeginCheckout(ZetaModel):
    pass

class logCampaignDetails(ZetaModel):
    pass

class logEarnVirtualCurrency(ZetaModel):
    pass

class logEvent(ZetaModel):
    pass

class logGenerateLead(ZetaModel):
    pass

class logJoinGroup(ZetaModel):
    pass

class logLevelEnd(ZetaModel):
    pass

class logLevelStart(ZetaModel):
    pass

class logLevelUp(ZetaModel):
    pass

class logLogin(ZetaModel):
    pass

class logPostScore(ZetaModel):
    pass

class logPurchase(ZetaModel):
    pass

class logRefund(ZetaModel):
    pass

class logRemoveFromCart(ZetaModel):
    pass

class logScreenView(ZetaModel):
    pass

class logSearch(ZetaModel):
    pass

class logSelectContent(ZetaModel):
    pass

class logSelectItem(ZetaModel):
    pass

class logSelectPromotion(ZetaModel):
    pass

class logSetCheckoutOption(ZetaModel):
    pass

class logShare(ZetaModel):
    pass

class logSignUp(ZetaModel):
    pass

class logSpendVirtualCurrency(ZetaModel):
    pass

class logTransaction(ZetaModel):
    pass

class logTutorialBegin(ZetaModel):
    pass

class logTutorialComplete(ZetaModel):
    pass

class logType(ZetaModel):
    pass

class logUnlockAchievement(ZetaModel):
    pass

class logViewCart(ZetaModel):
    pass

class logViewItem(ZetaModel):
    pass

class logViewItemList(ZetaModel):
    pass

class logViewPromotion(ZetaModel):
    pass

class logViewSearchResults(ZetaModel):
    pass

class logentry(ZetaModel):
    message: Optional[Any] = Field(default=None, alias='message')
    params: Optional[Any] = Field(default=None, alias='params')

class longPressDelayTimeout(ZetaModel):
    pass

class m(ZetaModel):
    pass

class makeLazyBundleRegistrar(ZetaModel):
    pass

class makeShareableCloneRecursive(ZetaModel):
    pass

class map(ZetaModel):
    pass

class mapKeys(ZetaModel):
    pass

class markBackgroundSpan(ZetaModel):
    pass

class markEntrySessionLanded(ZetaModel):
    pass

class markExternalEntry(ZetaModel):
    surface: Optional[Any] = Field(default=None, alias='surface')
    destination: Optional[Any] = Field(default=None, alias='destination')
    at: Optional[Any] = Field(default=None, alias='at')

class markHomeFeedRendered(ZetaModel):
    pass

class markRequested(ZetaModel):
    pass

class markSpanAsTracerProviderSpan(ZetaModel):
    pass

class markSpanForOtelSourceInference(ZetaModel):
    pass

class markSpanSourceAsExplicit(ZetaModel):
    pass

class marker(ZetaModel):
    pass

class markerEnd(ZetaModel):
    pass

class markerMid(ZetaModel):
    pass

class markerStart(ZetaModel):
    pass

class mask(ZetaModel):
    pass

class matchingFormats(ZetaModel):
    pass

class materializePaint(ZetaModel):
    pass

class matrix(ZetaModel):
    pass

class matrixTransform(ZetaModel):
    x: Optional[Any] = Field(default=None, alias='x')
    y: Optional[Any] = Field(default=None, alias='y')

class max(ZetaModel):
    pass

class maxLength(ZetaModel):
    pass

class maximize(ZetaModel):
    pass

class maximumFractionDigits(ZetaModel):
    pass

class mediaPlaybackRequiresUserAction(ZetaModel):
    pass

class memoizedProps(ZetaModel):
    pass

class memoizedState(ZetaModel):
    pass

class menu(ZetaModel):
    pass

class mergeAnimateProp(ZetaModel):
    pass

class mergeRefs(ZetaModel):
    pass

class message(ZetaModel):
    pass

class messageId(ZetaModel):
    pass

class messageType(ZetaModel):
    pass

class meta(ZetaModel):
    pass

class methods(ZetaModel):
    pass

class min(ZetaModel):
    x: Optional[Any] = Field(default=None, alias='x')
    y: Optional[Any] = Field(default=None, alias='y')

class minimumFractionDigits(ZetaModel):
    pass

class minute(ZetaModel):
    pass

class missingPlus(ZetaModel):
    pass

class mobileReplayOptions(ZetaModel):
    pass

class mode(ZetaModel):
    pass

class moduleId(ZetaModel):
    style: Optional[Any] = Field(default=None, alias='style')

class month(ZetaModel):
    pass

class mount(ZetaModel):
    is_on_submit: Optional[Any] = Field(default=None, alias='isOnSubmit')
    is_on_blur: Optional[Any] = Field(default=None, alias='isOnBlur')
    is_on_change: Optional[Any] = Field(default=None, alias='isOnChange')
    is_on_all: Optional[Any] = Field(default=None, alias='isOnAll')
    is_on_touch: Optional[Any] = Field(default=None, alias='isOnTouch')

class mouse(ZetaModel):
    pass

class moved(ZetaModel):
    pass

class msFromTime(ZetaModel):
    pass

class msecs(ZetaModel):
    pass

class multi(ZetaModel):
    pass

class multiline(ZetaModel):
    pass

class multiplyMatrices(ZetaModel):
    a: Optional[Any] = Field(default=None, alias='a')
    c: Optional[Any] = Field(default=None, alias='c')
    e: Optional[Any] = Field(default=None, alias='e')
    b: Optional[Any] = Field(default=None, alias='b')
    d: Optional[Any] = Field(default=None, alias='d')
    f: Optional[Any] = Field(default=None, alias='f')

class name(ZetaModel):
    pass

class namespace(ZetaModel):
    pass

class nativeEvent(ZetaModel):
    pass

class nativeID(ZetaModel):
    pass

class nav_decision(ZetaModel):
    pass

class needsOffscreenAlphaCompositing(ZetaModel):
    pass

class needsReset(ZetaModel):
    pass

class next(ZetaModel):
    pass

class nextCallId(ZetaModel):
    callback: Optional[Any] = Field(default=None, alias='callback')
    start_time: Optional[Any] = Field(default=None, alias='startTime')

class nextEventSeq(ZetaModel):
    pass

class nextId(ZetaModel):
    pass

class nextSensorId(ZetaModel):
    pass

class noop(ZetaModel):
    pass

class normal(ZetaModel):
    pass

class normalizeStackTracePath(ZetaModel):
    pass

class normalizeTextProp(ZetaModel):
    pass

class number(ZetaModel):
    pass

class objectHasProperty(ZetaModel):
    pass

class offset(ZetaModel):
    pass

class onActiveStateChange(ZetaModel):
    pass

class onBegin(ZetaModel):
    pass

class onBlur(ZetaModel):
    pass

class onChangeText(ZetaModel):
    pass

class onEnd(ZetaModel):
    pass

class onFinalize(ZetaModel):
    pass

class onFrame(ZetaModel):
    pass

class onGestureHandlerEvent(ZetaModel):
    pass

class onLayout(ZetaModel):
    pass

class onLoadEnd(ZetaModel):
    pass

class onLoadStart(ZetaModel):
    pass

class onPress(ZetaModel):
    pass

class onPressHeaderBarButtonItem(ZetaModel):
    pass

class onPressHeaderBarButtonMenuItem(ZetaModel):
    pass

class onPressIn(ZetaModel):
    pass

class onPressOut(ZetaModel):
    pass

class onShouldStartLoadWithRequest(ZetaModel):
    pass

class onStart(ZetaModel):
    pass

class onSubmit(ZetaModel):
    method: Optional[Any] = Field(default=None, alias='method')
    enc_type: Optional[Any] = Field(default=None, alias='encType')

class onSvgLayout(ZetaModel):
    pass

class onUpdate(ZetaModel):
    pass

class onerror(ZetaModel):
    pass

class onload(ZetaModel):
    pass

class onreadystatechange(ZetaModel):
    pass

class opacity(ZetaModel):
    pass

class openRedeemOfferCode(ZetaModel):
    pass

class opera10StackLineParser(ZetaModel):
    pass

class opera11StackLineParser(ZetaModel):
    pass

class options(ZetaModel):
    pass

class originWhitelist(ZetaModel):
    pass

class originalDate(ZetaModel):
    pass

class overScrollMode(ZetaModel):
    pass

class overshoot(ZetaModel):
    pass

class owner(ZetaModel):
    pass

class ownerSVGElement(ZetaModel):
    create_svg_point: Optional[Any] = Field(default=None, alias='createSVGPoint')
    create_svg_matrix: Optional[Any] = Field(default=None, alias='createSVGMatrix')

class p(ZetaModel):
    pass

class params(ZetaModel):
    action: Optional[Any] = Field(default=None, alias='action')
    route_param_list: Optional[Any] = Field(default=None, alias='routeParamList')

class parent_id(ZetaModel):
    pass

class parseUnicodeLanguageId(ZetaModel):
    pass

class parseUnicodeLocaleId(ZetaModel):
    pass

class parser(ZetaModel):
    pass

class password(ZetaModel):
    pass

class path(ZetaModel):
    pass

class pathParams(ZetaModel):
    store_type: Optional[Any] = Field(default=None, alias='storeType')

class pattern(ZetaModel):
    pass

class peekPendingDeepLink(ZetaModel):
    pass

class pendingId(ZetaModel):
    pass

class pendingLanes(ZetaModel):
    pass

class pendingProps(ZetaModel):
    pass

class pendingUpFlip(ZetaModel):
    pass

class period(ZetaModel):
    pass

class pingedLanes(ZetaModel):
    pass

class placeholderData(ZetaModel):
    pass

class plot_identifier(ZetaModel):
    pass

class plot_interaction_count_with_regen(ZetaModel):
    plot_updated_at: Optional[Any] = Field(default=None, alias='plot_updated_at')

class plots(ZetaModel):
    pass

class plural(ZetaModel):
    pass

class pluralCategories(ZetaModel):
    pass

class pointerEvents(ZetaModel):
    pass

class pooledCache(ZetaModel):
    pass

class populatedNationalNumberTemplate(ZetaModel):
    pass

class populatedNationalNumberTemplatePosition(ZetaModel):
    pass

class position(ZetaModel):
    pass

class possiblyViewableIndices(ZetaModel):
    pass

class pound(ZetaModel):
    pass

class precision(ZetaModel):
    pass

class preloadedRoutes(ZetaModel):
    pass

class prepareUIRegistry(ZetaModel):
    pass

class presentExternalPurchaseLinkIOS(ZetaModel):
    pass

class presentExternalPurchaseNoticeSheetIOS(ZetaModel):
    pass

class pressInLocation(ZetaModel):
    pass

class pressOutDelayTimeout(ZetaModel):
    touchable: Optional[Any] = Field(default=None, alias='touchable')

class prev(ZetaModel):
    pass

class prevLead(ZetaModel):
    pass

class previousPageX(ZetaModel):
    pass

class previousPageY(ZetaModel):
    pass

class previousTimeStamp(ZetaModel):
    pass

class previousViewTag(ZetaModel):
    pass

class processInset(ZetaModel):
    top: Optional[Any] = Field(default=None, alias='top')
    bottom: Optional[Any] = Field(default=None, alias='bottom')
    left: Optional[Any] = Field(default=None, alias='left')
    right: Optional[Any] = Field(default=None, alias='right')

class processInsetBlock(ZetaModel):
    top: Optional[Any] = Field(default=None, alias='top')
    bottom: Optional[Any] = Field(default=None, alias='bottom')

class processInsetInline(ZetaModel):
    left: Optional[Any] = Field(default=None, alias='left')
    right: Optional[Any] = Field(default=None, alias='right')

class processRadius(ZetaModel):
    pass

class profile_id(ZetaModel):
    pass

class profilingOptions(ZetaModel):
    pass

class progressiveRenderCount(ZetaModel):
    pass

class projectionDelta(ZetaModel):
    pass

class promise(ZetaModel):
    pass

class promotedProductListenerIOS(ZetaModel):
    remove: Optional[Any] = Field(default=None, alias='remove')

class propList(ZetaModel):
    pass

class propagationSpanId(ZetaModel):
    pass

class property(ZetaModel):
    pass

class props(ZetaModel):
    type_: Optional[Any] = Field(default=None, alias='type')
    children: Optional[Any] = Field(default=None, alias='children')

class protocol(ZetaModel):
    pass

class prototype(ZetaModel):
    pass

class pseudoElement(ZetaModel):
    pass

class publicInstance(ZetaModel):
    pass

class publicRootInstance(ZetaModel):
    pass

class purchaseErrorListener(ZetaModel):
    remove: Optional[Any] = Field(default=None, alias='remove')

class purchaseUpdatedListener(ZetaModel):
    pass

class pushTask(ZetaModel):
    pass

class query(ZetaModel):
    pass

class queryParams(ZetaModel):
    plot_id: Optional[Any] = Field(default=None, alias='plotId')

class queue(ZetaModel):
    state: Optional[Any] = Field(default=None, alias='state')
    dispatch: Optional[Any] = Field(default=None, alias='dispatch')
    action: Optional[Any] = Field(default=None, alias='action')
    pending: Optional[Any] = Field(default=None, alias='pending')

class r(ZetaModel):
    pass

class range(ZetaModel):
    pass

class rangeStart(ZetaModel):
    pass

class reactRouterBrowserTracingIntegration(ZetaModel):
    pass

class reactRouterV6BrowserTracingIntegration(ZetaModel):
    pass

class reactRouterV7BrowserTracingIntegration(ZetaModel):
    pass

class readyState(ZetaModel):
    pass

class reason(ZetaModel):
    width: Optional[Any] = Field(default=None, alias='width')
    quality: Optional[Any] = Field(default=None, alias='quality')

class recoverMissingDestination(ZetaModel):
    pass

class ref(ZetaModel):
    pass

class refCleanup(ZetaModel):
    pass

class refCount(ZetaModel):
    pass

class referenceType(ZetaModel):
    pass

class regexp(ZetaModel):
    pass

class register(ZetaModel):
    pass

class registerCustomProtocol(ZetaModel):
    pass

class registerGesture(ZetaModel):
    pass

class registerHandler(ZetaModel):
    pass

class registerOldGestureHandler(ZetaModel):
    pass

class registerPlugin(ZetaModel):
    pass

class registerRewardedAdEventListeners(ZetaModel):
    pass

class registerSkiaWorkletSerialization(ZetaModel):
    pass

class registerTokenPlugin(ZetaModel):
    pass

class registeredInheritance(ZetaModel):
    pass

class registeredInitialValues(ZetaModel):
    pass

class relationsSnapshot(ZetaModel):
    simultaneous_with: Optional[Any] = Field(default=None, alias='simultaneousWith')
    require_to_fail: Optional[Any] = Field(default=None, alias='requireToFail')

class relativeParent(ZetaModel):
    pass

class relativeTarget(ZetaModel):
    pass

class release(ZetaModel):
    pass

class remarkPlugins(ZetaModel):
    components: Optional[Any] = Field(default=None, alias='components')

class removeChildSpanFromSpan(ZetaModel):
    pass

class removeFromVariantTree(ZetaModel):
    pass

class removed(ZetaModel):
    pass

class reps(ZetaModel):
    pass

class request(ZetaModel):
    pass

class requestPurchase(ZetaModel):
    pass

class requestReceiptRefreshIOS(ZetaModel):
    pass

class requireGesturesToFail(ZetaModel):
    pass

class reset(ZetaModel):
    pass

class resetAnalyticsData(ZetaModel):
    pass

class resetEntryFunnelSessions(ZetaModel):
    pass

class resetFeedbackButtonManager(ZetaModel):
    pass

class resetFeedbackFormManager(ZetaModel):
    pass

class resetFeedbackWidgetManager(ZetaModel):
    pass

class resetListenerState(ZetaModel):
    pass

class resetScreenshotButtonManager(ZetaModel):
    pass

class resetVariableRegistries(ZetaModel):
    pass

class resolveBootProbeFailureKind(ZetaModel):
    pass

class resolveDurationParam(ZetaModel):
    pass

class resolveEntryOverlay(ZetaModel):
    pass

class resolveItemMainAxisSize(ZetaModel):
    pass

class resolveLandingSession(ZetaModel):
    target: Optional[Any] = Field(default=None, alias='target')
    surface: Optional[Any] = Field(default=None, alias='surface')
    entry_session_id: Optional[Any] = Field(default=None, alias='entrySessionId')

class resolveLowEndDevice(ZetaModel):
    pass

class resolveScopeParam(ZetaModel):
    pass

class resolvedOptions(ZetaModel):
    locale: Optional[Any] = Field(default=None, alias='locale')
    style: Optional[Any] = Field(default=None, alias='style')
    numeric: Optional[Any] = Field(default=None, alias='numeric')
    numbering_system: Optional[Any] = Field(default=None, alias='numberingSystem')

class resolvedRelativeTargetAt(ZetaModel):
    pass

class response(ZetaModel):
    pass

class restorePaint(ZetaModel):
    pass

class restorePurchases(ZetaModel):
    pass

class result(ZetaModel):
    pass

class resumingFrom(ZetaModel):
    pass

class _return(ZetaModel):
    pass

class rgb(ZetaModel):
    pass

class right(ZetaModel):
    pass

class rippleColor(ZetaModel):
    pass

class rippleRadius(ZetaModel):
    pass

class rootVariables(ZetaModel):
    pass

class roundMs(ZetaModel):
    pass

class routeName(ZetaModel):
    pass

class routes(ZetaModel):
    name: Optional[Any] = Field(default=None, alias='name')
    params: Optional[Any] = Field(default=None, alias='params')

class rx(ZetaModel):
    pass

class ry(ZetaModel):
    pass

class s(ZetaModel):
    pass

class safeRecordTurboModuleCall(ZetaModel):
    pass

class safeToRemove(ZetaModel):
    pass

class sampleRand(ZetaModel):
    pass

class sample_rate(ZetaModel):
    pass

class sampled(ZetaModel):
    pass

class sanitizeAnimationStyle(ZetaModel):
    pass

class sanitizeUrl(ZetaModel):
    pass

class scheduleFlushOperations(ZetaModel):
    pass

class scheduleOperationToBeFlushed(ZetaModel):
    pass

class screenTimeBlockingDisabled(ZetaModel):
    pass

class screen_time_blocked(ZetaModel):
    pass

class scrollEnabled(ZetaModel):
    pass

class scrollOffset(ZetaModel):
    pass

class sdk(ZetaModel):
    name: Optional[Any] = Field(default=None, alias='name')
    version: Optional[Any] = Field(default=None, alias='version')

class search(ZetaModel):
    pass

class second(ZetaModel):
    pass

class select(ZetaModel):
    pass

class selectAvailableLanguages(ZetaModel):
    pass

class selectDailyByLanguage(ZetaModel):
    pass

class selectLanguagesWithMetrics(ZetaModel):
    pass

class selectProperties(ZetaModel):
    pass

class selectScopeStats(ZetaModel):
    interaction_count: Optional[Any] = Field(default=None, alias='interactionCount')
    interaction_count_increase: Optional[Any] = Field(default=None, alias='interactionCountIncrease')
    interaction_count_percent_rank: Optional[Any] = Field(default=None, alias='interactionCountPercentRank')
    interaction_count_daily: Optional[Any] = Field(default=None, alias='interactionCountDaily')
    show_user_count: Optional[Any] = Field(default=None, alias='showUserCount')
    show_user_count_percent_rank: Optional[Any] = Field(default=None, alias='showUserCountPercentRank')
    show_user_count_daily: Optional[Any] = Field(default=None, alias='showUserCountDaily')
    show_to_press: Optional[Any] = Field(default=None, alias='showToPress')
    press_to_play: Optional[Any] = Field(default=None, alias='pressToPlay')
    play_to_success: Optional[Any] = Field(default=None, alias='playToSuccess')

class selectShowUserDailyByLanguage(ZetaModel):
    pass

class selectTotalScopeStats(ZetaModel):
    interaction_count: Optional[Any] = Field(default=None, alias='interactionCount')
    interaction_count_increase: Optional[Any] = Field(default=None, alias='interactionCountIncrease')
    interaction_count_percent_rank: Optional[Any] = Field(default=None, alias='interactionCountPercentRank')
    interaction_count_daily: Optional[Any] = Field(default=None, alias='interactionCountDaily')
    show_user_count: Optional[Any] = Field(default=None, alias='showUserCount')
    show_user_count_percent_rank: Optional[Any] = Field(default=None, alias='showUserCountPercentRank')
    show_user_count_daily: Optional[Any] = Field(default=None, alias='showUserCountDaily')
    show_to_press: Optional[Any] = Field(default=None, alias='showToPress')
    press_to_play: Optional[Any] = Field(default=None, alias='pressToPlay')
    play_to_success: Optional[Any] = Field(default=None, alias='playToSuccess')

class send(ZetaModel):
    pass

class seq(ZetaModel):
    pass

class serializableMappingCache(ZetaModel):
    pass

class set(ZetaModel):
    pass

class setAnalyticsCollectionEnabled(ZetaModel):
    pass

class setCapturedScopesOnSpan(ZetaModel):
    pass

class setConsent(ZetaModel):
    pass

class setDefaultEventParameters(ZetaModel):
    pass

class setEnabled(ZetaModel):
    pass

class setEventHandlerAttribute(ZetaModel):
    handle_event: Optional[Any] = Field(default=None, alias='handleEvent')

class setGlobalQueryErrorHandler(ZetaModel):
    pass

class setInstanceHandle(ZetaModel):
    pass

class setInterval(ZetaModel):
    pass

class setKeyboardVisibility(ZetaModel):
    pass

class setNormalizationDepthOverrideHint(ZetaModel):
    pass

class setOpacity(ZetaModel):
    pass

class setOptions(ZetaModel):
    pass

class setOwnerDocument(ZetaModel):
    pass

class setPendingDeepLink(ZetaModel):
    url: Optional[Any] = Field(default=None, alias='url')
    received_at_ms: Optional[Any] = Field(default=None, alias='receivedAtMs')
    source: Optional[Any] = Field(default=None, alias='source')
    seq: Optional[Any] = Field(default=None, alias='seq')

class setPendingDeepLinkListener(ZetaModel):
    pass

class setReactNativeModule(ZetaModel):
    pass

class setRootComponentCreationTimestampMs(ZetaModel):
    pass

class setSessionTimeoutDuration(ZetaModel):
    pass

class setSignupRoasInDay1User(ZetaModel):
    id_: Optional[Any] = Field(default=None, alias='id')
    created_at: Optional[Any] = Field(default=None, alias='createdAt')

class setSkipNormalizationHint(ZetaModel):
    pass

class setSpanDurationAsMeasurement(ZetaModel):
    pass

class setSpanDurationAsMeasurementOnSpan(ZetaModel):
    pass

class setSpanMeasurement(ZetaModel):
    pass

class setState(ZetaModel):
    pass

class setTimeout(ZetaModel):
    pass

class setUserId(ZetaModel):
    pass

class setUserProperties(ZetaModel):
    pass

class setUserProperty(ZetaModel):
    pass

class settings(ZetaModel):
    pass

class settled(ZetaModel):
    pass

class setupQueueMicrotask(ZetaModel):
    pass

class setupRequestAnimationFrame(ZetaModel):
    pass

class setupSetImmediate(ZetaModel):
    pass

class setupSetInterval(ZetaModel):
    pass

class setupSetTimeout(ZetaModel):
    pass

class setupTaskQueue(ZetaModel):
    timeout_callbacks: Optional[Any] = Field(default=None, alias='timeoutCallbacks')

class shallowEq(ZetaModel):
    pass

class shallowEqual(ZetaModel):
    pass

class shareableMappingCache(ZetaModel):
    pass

class shouldAttachHeaders(ZetaModel):
    pass

class shouldAutoRetryWebviewHost(ZetaModel):
    pass

class shouldClearBootScriptCache(ZetaModel):
    pass

class shouldClearImageCacheOnTrim(ZetaModel):
    pass

class shouldIgnoreOnError(ZetaModel):
    pass

class shouldInvalidateOnDocumentLoad(ZetaModel):
    pass

class shouldMarkDocumentLoadStart(ZetaModel):
    pass

class shouldReattachUnpainted(ZetaModel):
    pass

class shouldRecreateOnEntry(ZetaModel):
    pass

class shouldReduceMotion(ZetaModel):
    pass

class shouldSkipAnimations(ZetaModel):
    pass

class showBillingProgramInformationDialogAndroid(ZetaModel):
    pass

class showExternalPurchaseCustomLinkNoticeIOS(ZetaModel):
    pass

class showFeedbackButton(ZetaModel):
    pass

class showFeedbackForm(ZetaModel):
    pass

class showFeedbackWidget(ZetaModel):
    pass

class showInAppMessagesAndroid(ZetaModel):
    pass

class showManageSubscriptionsIOS(ZetaModel):
    pass

class showScreenshotButton(ZetaModel):
    pass

class showSpanDropWarning(ZetaModel):
    pass

class sibling(ZetaModel):
    pass

class sign(ZetaModel):
    pass

class simultaneousGestures(ZetaModel):
    pass

class sksgHostConfig(ZetaModel):
    pass

class slurpAllLineEndings(ZetaModel):
    pass

class socketId(ZetaModel):
    pass

class source(ZetaModel):
    pass

class sourceEvent(ZetaModel):
    pass

class spanContextSampled(ZetaModel):
    pass

class spanIsSampled(ZetaModel):
    pass

class spanIsSentrySpan(ZetaModel):
    pass

class spanIsTracerProviderSpan(ZetaModel):
    pass

class spanShouldInferOtelSource(ZetaModel):
    pass

class spanSourceWasExplicitlySet(ZetaModel):
    pass

class spanTimeInputToSeconds(ZetaModel):
    pass

class spanToJSON(ZetaModel):
    pass

class spanToStreamedSpanJSON(ZetaModel):
    pass

class spanToTraceContext(ZetaModel):
    parent_span_id: Optional[Any] = Field(default=None, alias='parent_span_id')
    span_id: Optional[Any] = Field(default=None, alias='span_id')
    trace_id: Optional[Any] = Field(default=None, alias='trace_id')

class spanToTraceHeader(ZetaModel):
    pass

class spanToTraceparentHeader(ZetaModel):
    pass

class spanToTransactionTraceContext(ZetaModel):
    parent_span_id: Optional[Any] = Field(default=None, alias='parent_span_id')
    span_id: Optional[Any] = Field(default=None, alias='span_id')
    trace_id: Optional[Any] = Field(default=None, alias='trace_id')
    data: Optional[Any] = Field(default=None, alias='data')
    op: Optional[Any] = Field(default=None, alias='op')
    status: Optional[Any] = Field(default=None, alias='status')
    origin: Optional[Any] = Field(default=None, alias='origin')
    links: Optional[Any] = Field(default=None, alias='links')

class src(ZetaModel):
    pass

class stackParser(ZetaModel):
    pass

class stackParserFromStackParserOptions(ZetaModel):
    pass

class stacktrace(ZetaModel):
    frames: Optional[Any] = Field(default=None, alias='frames')

class stale(ZetaModel):
    pass

class stale_host(ZetaModel):
    pass

class start(ZetaModel):
    pass

class startHomeFirstScreenImageWait(ZetaModel):
    pass

class startImageMemoryTrimListener(ZetaModel):
    pass

class startImpressionSession(ZetaModel):
    position: Optional[Any] = Field(default=None, alias='position')

class startJsStallProbe(ZetaModel):
    pass

class startListening(ZetaModel):
    pass

class startResumeScheduler(ZetaModel):
    pass

class startShakeListener(ZetaModel):
    pass

class startTime(ZetaModel):
    pass

class startTimestamp(ZetaModel):
    is_standalone: Optional[Any] = Field(default=None, alias='isStandalone')

class startValue(ZetaModel):
    pass

class state(ZetaModel):
    pass

class stateNode(ZetaModel):
    pass

class status(ZetaModel):
    filters: Optional[Any] = Field(default=None, alias='filters')

class status_code(ZetaModel):
    method: Optional[Any] = Field(default=None, alias='method')
    url: Optional[Any] = Field(default=None, alias='url')
    request_headers: Optional[Any] = Field(default=None, alias='request_headers')

class stdDeviation(ZetaModel):
    ref: Optional[Any] = Field(default=None, alias='ref')

class stiffness(ZetaModel):
    pass

class stopImageMemoryTrimListener(ZetaModel):
    pass

class stopListening(ZetaModel):
    pass

class stopResumeScheduler(ZetaModel):
    pass

class stopShakeListener(ZetaModel):
    pass

class storePreviousTraceInSessionStorage(ZetaModel):
    pass

class streamedSpanJsonToSerializedSpan(ZetaModel):
    pass

class stringToArray(ZetaModel):
    pass

class stripMetadataFromStackFrames(ZetaModel):
    pass

class stripSentryFramesAndReverse(ZetaModel):
    pass

class style(ZetaModel):
    pass

class subscribe(ZetaModel):
    pass

class subscribeTooltipTouch(ZetaModel):
    pass

class subscriptionBillingIssueListener(ZetaModel):
    remove: Optional[Any] = Field(default=None, alias='remove')

class subscriptionStatusIOS(ZetaModel):
    pass

class subtreeFlags(ZetaModel):
    pass

class suppressHighlighting(ZetaModel):
    pass

class suspendedLanes(ZetaModel):
    pass

class suspense(ZetaModel):
    pass

class switchLayoutGroup(ZetaModel):
    pass

class symbol(ZetaModel):
    pass

class syncBreadcrumbToNative(ZetaModel):
    pass

class syncIOS(ZetaModel):
    pass

class synchronousShadowStateUpdatesEnabled(ZetaModel):
    pass

class tabIndex(ZetaModel):
    pass

class table(ZetaModel):
    pass

class tag(ZetaModel):
    pass

class tagName(ZetaModel):
    pass

class tags(ZetaModel):
    frames: Optional[Any] = Field(default=None, alias='frames')

class takePendingEvents(ZetaModel):
    pass

class taps(ZetaModel):
    pass

class target(ZetaModel):
    pass

class targetDelta(ZetaModel):
    pass

class targetLayout(ZetaModel):
    pass

class targetWithTransforms(ZetaModel):
    x: Optional[Any] = Field(default=None, alias='x')
    y: Optional[Any] = Field(default=None, alias='y')

class test(ZetaModel):
    pass

class testID(ZetaModel):
    pass

class testOnly_onHoverIn(ZetaModel):
    pass

class testOnly_onHoverOut(ZetaModel):
    pass

class testOnly_onLongPress(ZetaModel):
    pass

class testOnly_onPress(ZetaModel):
    pass

class testOnly_onPressIn(ZetaModel):
    pass

class testOnly_onPressOut(ZetaModel):
    pass

class text(ZetaModel):
    pass

class textContent(ZetaModel):
    pass

class textZoom(ZetaModel):
    pass

class that(ZetaModel):
    pass

class then(ZetaModel):
    pass

class throwOnError(ZetaModel):
    pass

class time(ZetaModel):
    pass

class timeInterval(ZetaModel):
    pass

class timeZone(ZetaModel):
    pass

class timeZoneName(ZetaModel):
    pass

class timeline(ZetaModel):
    pass

class timeoutId(ZetaModel):
    pass

class timestamp(ZetaModel):
    pass

class timestampInSeconds(ZetaModel):
    pass

class tintColor(ZetaModel):
    pass

class to(ZetaModel):
    pass

class toAppMemoryBucket(ZetaModel):
    pass

class toLogicalGestureValue(ZetaModel):
    pass

class toPhysicalHorizontalValue(ZetaModel):
    pass

class toStaticKeyPrefix(ZetaModel):
    pass

class toString(ZetaModel):
    pass

class toValue(ZetaModel):
    pass

class toWebviewLowEndDevice(ZetaModel):
    pass

class tokenize(ZetaModel):
    pass

class top(ZetaModel):
    pass

class topLevelTypeToEventType(ZetaModel):
    pass

class topic(ZetaModel):
    pass

class total_time_spent(ZetaModel):
    pass

class touchActive(ZetaModel):
    pass

class touchEntrySession(ZetaModel):
    pass

class touchSoundDisabled(ZetaModel):
    pass

class touchableDelayTimeout(ZetaModel):
    width: Optional[Any] = Field(default=None, alias='width')
    height: Optional[Any] = Field(default=None, alias='height')

class trace(ZetaModel):
    pass

class traceAsyncOperation(ZetaModel):
    code: Optional[Any] = Field(default=None, alias='code')
    message: Optional[Any] = Field(default=None, alias='message')

class traceId(ZetaModel):
    ignore_resource_spans: Optional[Any] = Field(default=None, alias='ignoreResourceSpans')
    ignore_performance_api_spans: Optional[Any] = Field(default=None, alias='ignorePerformanceApiSpans')
    span_streaming_enabled: Optional[Any] = Field(default=None, alias='spanStreamingEnabled')

class trace_id(ZetaModel):
    pass

class trackSignupRoasInDay1(ZetaModel):
    pass

class transaction_id(ZetaModel):
    pass

class transaction_info(ZetaModel):
    pass

class transaction_name(ZetaModel):
    pass

class transform(ZetaModel):
    pass

class transformIntoHandlerTags(ZetaModel):
    pass

class transformers(ZetaModel):
    pass

class translucent(ZetaModel):
    pass

class transport(ZetaModel):
    pass

class transportOptions(ZetaModel):
    pass

class traverseFiber(ZetaModel):
    pass

class trim(ZetaModel):
    pass

class trimLines(ZetaModel):
    pass

class truthyAndArrayPredicate(ZetaModel):
    pass

class truthyOrArrayPredicate(ZetaModel):
    pass

class ttl(ZetaModel):
    pass

class type(ZetaModel):
    pass

class types(ZetaModel):
    pass

class tzParseTimezone(ZetaModel):
    pass

class u(ZetaModel):
    pass

class underlayColor(ZetaModel):
    pass

class unit(ZetaModel):
    pass

class unitDisplay(ZetaModel):
    pass

class universalVariables(ZetaModel):
    pass

class unknown(ZetaModel):
    pass

class unregisterGesture(ZetaModel):
    pass

class unregisterHandler(ZetaModel):
    pass

class unregisterOldGestureHandler(ZetaModel):
    pass

class unstable_hasComponent(ZetaModel):
    pass

class unsubscribe(ZetaModel):
    pass

class unwrapDisallowed(ZetaModel):
    pass

class updateAndNotify(ZetaModel):
    pass

class updateMemoryDeviceProfile(ZetaModel):
    pass

class updateProps(ZetaModel):
    pass

class updateQueue(ZetaModel):
    pass

class updateResponderEventValue(ZetaModel):
    pass

class updateSpanName(ZetaModel):
    pass

class url(ZetaModel):
    pass

class urlObject(ZetaModel):
    pass

class urlQueryIsSerialized(ZetaModel):
    pass

class urlTransform(ZetaModel):
    pass

class useChartFont(ZetaModel):
    pass

class useContainer(ZetaModel):
    pass

class useContextBridge(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')

class useContextMap(ZetaModel):
    pass

class useController(ZetaModel):
    pass

class useFiber(ZetaModel):
    pass

class useFieldArray(ZetaModel):
    pass

class useForceRender(ZetaModel):
    pass

class useForm(ZetaModel):
    get: Optional[Any] = Field(default=None, alias='get')

class useFormContext(ZetaModel):
    pass

class useFormState(ZetaModel):
    pass

class useHomeFirstScreenImageHold(ZetaModel):
    pass

class useHomeFirstScreenImagesReleased(ZetaModel):
    pass

class useInvalidateMyFeedPostDrafts(ZetaModel):
    query_key: Optional[Any] = Field(default=None, alias='queryKey')

class useIsPresent(ZetaModel):
    pass

class useKeyboardContext(ZetaModel):
    pass

class useLongPressGesture(ZetaModel):
    pass

class useMergeRefs(ZetaModel):
    pass

class useNearestChild(ZetaModel):
    pass

class useNearestParent(ZetaModel):
    pass

class usePresence(ZetaModel):
    pass

class useTapGesture(ZetaModel):
    pass

class useWatch(ZetaModel):
    pass

class useWebEventHandlers(ZetaModel):
    on_gesture_handler_event: Optional[Any] = Field(default=None, alias='onGestureHandlerEvent')
    on_gesture_handler_state_change: Optional[Any] = Field(default=None, alias='onGestureHandlerStateChange')
    on_gesture_handler_touch_event: Optional[Any] = Field(default=None, alias='onGestureHandlerTouchEvent')

class userChoiceBillingListenerAndroid(ZetaModel):
    pass

class userInterfaceStyle(ZetaModel):
    pass

class username(ZetaModel):
    pass

class v(ZetaModel):
    pass

class validateAnimatedStyles(ZetaModel):
    pass

class value(ZetaModel):
    pass

class valueFromSidedNumber(ZetaModel):
    pass

class valueSetter(ZetaModel):
    pass

class velocity(ZetaModel):
    pass

class verifyAppOwnership(ZetaModel):
    pass

class verifyPurchase(ZetaModel):
    pass

class verifyPurchaseWithProvider(ZetaModel):
    pass

class version(ZetaModel):
    major: Optional[Any] = Field(default=None, alias='major')
    minor: Optional[Any] = Field(default=None, alias='minor')
    patch: Optional[Any] = Field(default=None, alias='patch')
    prerelease: Optional[Any] = Field(default=None, alias='prerelease')

class version_code(ZetaModel):
    pass

class version_name(ZetaModel):
    pass

class viewRef(ZetaModel):
    pass

class viewableIndices(ZetaModel):
    pass

class viewedPlotIds(ZetaModel):
    pass

class visitParents(ZetaModel):
    value: Optional[Any] = Field(default=None, alias='value')

class visualElement(ZetaModel):
    layout_id: Optional[Any] = Field(default=None, alias='layoutId')
    layout: Optional[Any] = Field(default=None, alias='layout')
    animation_type: Optional[Any] = Field(default=None, alias='animationType')
    transition: Optional[Any] = Field(default=None, alias='transition')

class w(ZetaModel):
    pass

class warmLanes(ZetaModel):
    pass

class warn(ZetaModel):
    pass

class webviewDebuggingEnabled(ZetaModel):
    pass

class weekStartsOn(ZetaModel):
    pass

class weekday(ZetaModel):
    pass

class width(ZetaModel):
    pass

class winjsStackLineParser(ZetaModel):
    pass

class withSentryReactRouterV6Routing(ZetaModel):
    pass

class withSentryReactRouterV7Routing(ZetaModel):
    pass

class wrap(ZetaModel):
    pass

class wrapAllNativeModules(ZetaModel):
    pass

class wrapCreateBrowserRouter(ZetaModel):
    pass

class wrapCreateBrowserRouterV6(ZetaModel):
    pass

class wrapCreateBrowserRouterV7(ZetaModel):
    pass

class wrapCreateMemoryRouter(ZetaModel):
    pass

class wrapCreateMemoryRouterV6(ZetaModel):
    pass

class wrapCreateMemoryRouterV7(ZetaModel):
    pass

class wrapExpoRouterErrorBoundary(ZetaModel):
    pass

class wrapReactRouterRouting(ZetaModel):
    pass

class wrapTurboModule(ZetaModel):
    pass

class wrapUseRoutes(ZetaModel):
    pass

class wrapUseRoutesV6(ZetaModel):
    pass

class wrapUseRoutesV7(ZetaModel):
    pass

class wrapper(ZetaModel):
    pass

class x(ZetaModel):
    pass

class x0(ZetaModel):
    pass

class x1(ZetaModel):
    pass

class x2(ZetaModel):
    pass

class xyz(ZetaModel):
    pass

class y(ZetaModel):
    pass

class y0(ZetaModel):
    pass

class y1(ZetaModel):
    pass

class y2(ZetaModel):
    pass

class year(ZetaModel):
    pass

class zero(ZetaModel):
    pass

class 각주(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')

class 전체동의(ZetaModel):
    messages: Optional[Any] = Field(default=None, alias='messages')
